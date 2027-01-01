import sys,re
for f in sys.argv[2:]:
    t=open(f+".js",encoding="utf-8").read(); i=t.find("sc.on("); i = i if i>=0 else t.index("\n")+1
    print("===",f); print("  C:", " ; ".join(re.findall(r'\bt\w{1,2} = WE?\([^)]*\)[^,;]*', t))[:260]); print("  ", t[i:i+int(sys.argv[1])].replace("\n"," "))
