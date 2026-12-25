// Erdős #125 finite census: A = {sum of distinct powers of 3} (base-3 digits 0/1),
// B = {sum of distinct powers of 4} (base-4 digits 0/1), including 3^0=4^0=1 as
// separate powers. Bitset subset-sum: S |= S<<p for each power p<=X, truncated.
// Usage: ./solver X   (prints counts at powers of 10, record gaps/runs)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
int main(int argc,char**argv){
 long long X=atoll(argv[1]);
 size_t W=(X+64)/64;
 uint64_t *s=calloc(W,8); if(!s)return 1;
 s[0]=1;
 long long powers[64]; int np=0;
 for(long long p=1;p<=X;p*=3){powers[np++]=p; if(p>X/3)break;}
 for(long long p=1;p<=X;p*=4){powers[np++]=p; if(p>X/4)break;}
 // sort powers ascending (not required)
 for(int i=0;i<np;i++)for(int j=i+1;j<np;j++)if(powers[j]<powers[i]){long long t=powers[i];powers[i]=powers[j];powers[j]=t;}
 for(int i=0;i<np;i++){
   long long p=powers[i]; size_t ws=p/64; int bs=p%64;
   for(size_t w=W;w-- >0;){
     uint64_t v=0;
     if(w>=ws){ v=s[w-ws]<<bs; if(bs && w>ws) v|=s[w-ws-1]>>(64-bs); }
     s[w]|=v;
   }
   fprintf(stderr,"power %lld done\n",p);
 }
 // mask excess
 int excess=W*64-(X+1); if(excess) s[W-1] &= (~0ULL>>(excess));
 long long checkpoints[]={100,1000,10000,100000,1000000,10000000,100000000,1000000000LL,10000000000LL};
 long long count=0, prev=-1, bestgap=0,bestgap_at=-1, run=0,bestr=0,bestr_at=-1;
 int ci=0;
 printf("X %lld\n",X);
 for(long long x=0;x<=X;x++){
   int bit=(s[x/64]>>(x%64))&1;
   if(bit){ count++; if(prev>=0 && x-prev>bestgap){bestgap=x-prev;bestgap_at=prev; printf("record_gap %lld after %lld next %lld\n",bestgap,prev,x);} if(run>bestr){bestr=run;bestr_at=x-run; printf("record_missing_run %lld starting %lld ending %lld\n",bestr,bestr_at,x-1);} prev=x; run=0; }
   else { run++; }
   while(ci<9 && checkpoints[ci]==x){ printf("count_le %lld %lld density %.10f\n",x,count,(double)count/(x+1)); ci++; }
 }
 printf("count_le_X %lld density %.12f\n",count,(double)count/(X+1));
 printf("max_gap %lld after %lld next %lld\n",bestgap,bestgap_at,bestgap_at+bestgap);
 printf("max_completed_missing_run %lld starting %lld ending %lld\n",bestr,bestr_at,bestr_at+bestr-1);
 printf("final_incomplete_missing_run %lld starting %lld ending %lld\n",run,X-run+1,X);
 printf("last_element %lld\n",prev);
 return 0;
}
