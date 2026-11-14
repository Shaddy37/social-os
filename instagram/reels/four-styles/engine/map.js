function mapT(t,M){if(t<=M[0][0])return M[0][1]+(t-M[0][0]);for(let i=1;i<M.length;i++){if(t<=M[i][0]){const a=M[i-1],b=M[i];const f=(b[0]-a[0])>1e-6?(t-a[0])/(b[0]-a[0]):1;return a[1]+(b[1]-a[1])*f;}}const L=M[M.length-1];return L[1]+(t-L[0]);}
function useMap(M){const s=window.seek;window.seek=t=>s(mapT(t,M));}
