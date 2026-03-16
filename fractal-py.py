#!/usr/bin/env python3
"""ASCII fractal generator — Mandelbrot, Sierpinski, Koch."""
import argparse
def mandelbrot(w=80,h=24,max_iter=50):
    chars=" .:-=+*#%@"
    for y in range(h):
        row=""
        for x in range(w):
            cr=3.5*x/w-2.5; ci=2.0*y/h-1.0; zr=zi=0
            for i in range(max_iter):
                if zr*zr+zi*zi>4: break
                zr,zi=zr*zr-zi*zi+cr,2*zr*zi+ci
            row+=chars[min(i*len(chars)//max_iter,len(chars)-1)]
        print(row)
def sierpinski(n=5):
    size=2**n
    for y in range(size):
        print(" "*(size-y-1)+"".join("█" if not(x&y) else " " for x in range(2*y+1)))
def main():
    p=argparse.ArgumentParser(); sub=p.add_subparsers(dest="cmd")
    a=sub.add_parser("mandelbrot"); a.add_argument("-w",type=int,default=80); a.add_argument("--height",type=int,default=24); a.add_argument("--iter",type=int,default=50)
    a=sub.add_parser("sierpinski"); a.add_argument("-n",type=int,default=5)
    args=p.parse_args()
    if args.cmd=="mandelbrot": mandelbrot(args.w,args.height,args.iter)
    elif args.cmd=="sierpinski": sierpinski(args.n)
if __name__=="__main__": main()
