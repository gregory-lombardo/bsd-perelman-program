# Script de calcul (Python pur, sans bibliotheque externe) - v1.1
# Calcule a_p par comptage de points, puis L(E_D,1) des tordues de 389a1.
# Lancer : python3 verif_389a1_tordues.py
import math
N=389
M=14000
def leg(a,p):
    a%=p
    if a==0: return 0
    return 1 if pow(a,(p-1)//2,p)==1 else -1
sieve=[True]*(M+1); primes=[]
spf=list(range(M+1))
for i in range(2,M+1):
    if sieve[i]:
        primes.append(i)
        for j in range(i*i,M+1,i):
            if sieve[j]: sieve[j]=False; spf[j]=min(spf[j],i) if spf[j]!=j else i
def apE(p):
    if p==389: return -1
    if p==2:
        c=sum(1 for x in range(2) for y in range(2) if (y*y+y-(x**3+x*x-2*x))%2==0)
        return p-c
    return -sum(leg(4*(x**3+x*x-2*x)+1,p) for x in range(p))
apv={p:apE(p) for p in primes}
print("a_p:",[apv[p] for p in primes[:8]],"a11=",apv[11],"#E(F11)=",12-apv[11])
def kron(D,p):  # Kronecker symbol (D/p), p prime
    if p==2:
        if D%2==0: return 0
        return 1 if D%8 in (1,7) else -1
    return leg(D,p)
def factor(n):
    f={}
    while n>1:
        p=spf[n]; f[p]=f.get(p,0)+1; n//=p
    return f
def an(nmax,D):
    a=[0]*(nmax+1); a[1]=1
    for n in range(2,nmax+1):
        v=1
        for p,e in factor(n).items():
            ap=apv[p]*kron(D,p)
            if p==389 or ap==0 and False: t=ap**e
            else:
                x0,x1=1,ap
                for _ in range(e-1): x0,x1=x1,ap*x1-p*x0
                t=x1
            v*=t
        a[n]=v
    return a
def L1(D):
    ND=N*D*D; s=math.sqrt(ND); nmax=min(M,int(s*9))
    a=an(nmax,D)
    return 2*sum(a[n]/n*math.exp(-2*math.pi*n/s) for n in range(1,nmax+1)), nmax, s*9
print("E:",L1(1))
for D in [-7,-19,-35,-8,-39,-43,-83]:
    r,nm,need=L1(D)
    print(D,"(D/11)=",leg(D,11),"(D/389)=",leg(D,389),"L~%.4f"%r,"nmax",nm,"need~%d"%need)

print("--- test du nombre racine w par independance en t ---")
def Lt(D,t,w):
    ND=N*D*D; s=math.sqrt(ND); nmax=min(M,int(s*9*max(t,1/t)))
    a=an(nmax,D)
    return sum(a[n]/n*(math.exp(-2*math.pi*n*t/s)+w*math.exp(-2*math.pi*n/(t*s))) for n in range(1,nmax+1))
for D in [-7,-35,-8,-39,-43]:
    out=[]
    for w in (1,-1):
        out.append((w,round(Lt(D,1.0,w),5),round(Lt(D,1.25,w),5)))
    print(D,out)

print("--- facteurs pour D=-39 = (-3)*13 ---")
for D in [-3,13]:
    for t in (1.0,1.2):
        print(D,t,"w=+1:",round(Lt(D,t,1),5),"(D/389)=",leg(D,389))
