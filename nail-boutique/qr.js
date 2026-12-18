// Small QR encoder: byte mode, error level M, versions 1-8, mask 0
function qrMatrix(text){
  // data bytes per block, check bytes per block, blocks, blocks with one extra data byte
  const V=[0,[16,10,1,0],[28,16,1,0],[44,26,1,0],[32,18,2,0],[43,24,2,0],[27,16,4,0],[31,18,4,0],[38,22,2,2]];
  const AL=[0,[],[6,18],[6,22],[6,26],[6,30],[6,34],[6,22,38],[6,24,42]];
  const by=[...new TextEncoder().encode(text)];let v=1,cap;
  for(;;v++){if(v>8)throw Error('too long');const[d,,n,l]=V[v];cap=d*n+(d+1)*l;if(by.length+2<=cap)break}
  const[dl,ec,n1,n2]=V[v],N=17+4*v,bits=[],put=(x,l)=>{for(let i=l-1;i>=0;i--)bits.push(x>>i&1)};
  put(4,4);put(by.length,8);by.forEach(b=>put(b,8));
  for(let i=0;i<4&&bits.length<cap*8;i++)bits.push(0);while(bits.length%8)bits.push(0);
  const D=[];for(let i=0;i<bits.length;i+=8)D.push(parseInt(bits.slice(i,i+8).join(''),2));
  for(let p=0;D.length<cap;p^=1)D.push(p?17:236);
  const E=[],G=[];let x=1;for(let i=0;i<255;i++){E[i]=x;G[x]=i;x<<=1;if(x>255)x^=285}
  const mul=(a,b)=>a&&b?E[(G[a]+G[b])%255]:0;
  let g=[1];for(let i=0;i<ec;i++){const r=Array(g.length+1).fill(0);g.forEach((c,j)=>{r[j]^=c;r[j+1]^=mul(c,E[i])});g=r}
  const bl=[],ecs=[];let o=0;
  for(let i=0;i<n1+n2;i++){const L=dl+(i>=n1?1:0),b=D.slice(o,o+L);o+=L;const r=[...b,...Array(ec).fill(0)];
    for(let k=0;k<L;k++){const c=r[k];if(c)g.forEach((y,j)=>r[k+j]^=mul(y,c))}bl.push(b);ecs.push(r.slice(L))}
  const out=[];for(let i=0;i<=dl;i++)bl.forEach(b=>i<b.length&&out.push(b[i]));for(let i=0;i<ec;i++)ecs.forEach(b=>out.push(b[i]));
  const M=[...Array(N)].map(()=>Array(N).fill(0)),F=[...Array(N)].map(()=>Array(N).fill(0));
  const set=(r,c,b)=>{if(r>=0&&c>=0&&r<N&&c<N){M[r][c]=b?1:0;F[r][c]=1}};
  for(let i=0;i<N;i++){set(6,i,i%2==0);set(i,6,i%2==0)}
  [[0,0],[0,N-7],[N-7,0]].forEach(([r,c])=>{for(let i=-1;i<8;i++)for(let j=-1;j<8;j++){const q=Math.max(Math.abs(i-3),Math.abs(j-3));set(r+i,c+j,q!=2&&q!=4)}});
  AL[v].forEach((r,i)=>AL[v].forEach((c,j)=>{const z=AL[v].length-1;if(!(i==0&&j==0||i==0&&j==z||i==z&&j==0))for(let a=-2;a<3;a++)for(let b=-2;b<3;b++)set(r+a,c+b,Math.max(Math.abs(a),Math.abs(b))!=1)}));
  let rem=0;for(let i=0;i<10;i++)rem=rem<<1^(rem>>9)*0x537;const fm=rem^0x5412,bt=i=>fm>>i&1;
  for(let i=0;i<6;i++)set(i,8,bt(i));set(7,8,bt(6));set(8,8,bt(7));set(8,7,bt(8));for(let i=9;i<15;i++)set(8,14-i,bt(i));
  for(let i=0;i<8;i++)set(8,N-1-i,bt(i));for(let i=8;i<15;i++)set(N-15+i,8,bt(i));set(N-8,8,1);
  if(v>=7){let r=v;for(let i=0;i<12;i++)r=r<<1^(r>>11)*0x1f25;const b=v<<12|r;for(let i=0;i<18;i++){const a=N-11+i%3,c=Math.floor(i/3);set(a,c,b>>i&1);set(c,a,b>>i&1)}}
  let k=0;
  for(let c=N-1;c>=1;c-=2){if(c==6)c=5;for(let w=0;w<N;w++)for(let j=0;j<2;j++){const cc=c-j,up=(c+1&2)==0,r=up?N-1-w:w;
    if(!F[r][cc]){const b=k<out.length*8?out[k>>3]>>7-(k&7)&1:0;k++;M[r][cc]=b^((r+cc)%2==0?1:0)}}}
  return M}
function drawQR(cv,text){
  const m=qrMatrix(text),s=8,q=4,n=m.length+2*q;cv.width=cv.height=n*s;const x=cv.getContext('2d');
  x.fillStyle='#fff';x.fillRect(0,0,n*s,n*s);x.fillStyle='#2f3a28';
  m.forEach((r,i)=>r.forEach((b,j)=>b&&x.fillRect((j+q)*s,(i+q)*s,s,s)))}
