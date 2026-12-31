import os,re,pathlib
r=pathlib.Path("tg")
def edit(p,pat,new,flags=0):
    s=p.read_text(encoding="utf-8"); t,n=re.subn(pat,new,s,flags=flags)
    if n: p.write_text(t,encoding="utf-8")
    return n
bv=r/"TMessagesProj/src/main/java/org/telegram/messenger/BuildVars.java"
assert edit(bv,r"(APP_ID\s*=\s*)\d+",lambda m:m[1]+str(int(os.environ["API_ID"])))
assert edit(bv,r'(APP_HASH\s*=\s*)"[^"]*"',lambda m:m[1]+'"'+os.environ["API_HASH"].strip()+'"')
# свой пакет, чтобы ставился рядом с официальным Telegram
assert edit(r/"gradle.properties",r"(?m)^APP_PACKAGE=.*","APP_PACKAGE=org.novngram.messenger")
for p in r.rglob("google-services.json"): edit(p,r"org\.telegram\.messenger","org.novngram.messenger")
for p in r.glob("TMessagesProj/src/main/res/values*/strings.xml"):
    edit(p,r'(<string name="AppName(?:Beta)?">)[^<]*',r"\1Novngram")
icon='''<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108">
<path android:fillColor="#17212B" android:pathData="M0,0h108v108h-108z"/>
<path android:fillColor="#4EA4F6" android:pathData="M36,78V30h9l19,30V30h9v48h-9L45,48v30z"/>
</vector>'''
d=r/"TMessagesProj/src/main/res/drawable"; d.mkdir(exist_ok=True); (d/"novn_icon.xml").write_text(icon)
n=sum(edit(p,r'(android:(?:icon|roundIcon)=)"@mipmap/[^"]*"',r'\1"@drawable/novn_icon"') for p in r.glob("TMessagesProj*/**/AndroidManifest*.xml"))
print("значков заменено:",n); assert n

