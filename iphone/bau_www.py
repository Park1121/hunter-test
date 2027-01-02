"""Baut den Inhalt der iPhone-App nach www/ aus der fertigen Web-App im Ordner darueber.
Test-Repo -> Test-App (nur lokal). Repo der echten App -> echte App mit Server."""
import sys,os,re,shutil,subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W=os.environ.get('WEBAPP') or ('..' if os.path.exists('../index.html') else '/home/claude/hunter-test')
shutil.rmtree('www',ignore_errors=True);os.makedirs('www/mp')
s=open(W+'/index.html',encoding='utf-8').read();test='__TEST_LOCAL=1' in s
a='<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.45.4/dist/umd/supabase.js"></script>'
if not test:
    assert s.count(a)==1;s=s.replace(a,'<script src="supabase.js"></script>');shutil.copy('node_modules/@supabase/supabase-js/dist/umd/supabase.js','www/')
assert s.count('</head>')==1 and 'const hkP=' in s,'Web-App ist zu alt (vor v193)'
s=re.sub(r'<link rel="manifest"[^>]*>\n?','',s).replace('</head>','<script src="nat.js"></script>\n</head>')
open('www/index.html','w',encoding='utf-8').write(s)
subprocess.check_call(['npx','esbuild','nat.js','--bundle','--minify','--format=iife','--target=safari16','--outfile=www/nat.js','--log-level=error'])
for f in('lang-en.js','lang-ko.js','datenschutz.html','impressum.html','agb.html','privacy.html','imprint.html','terms.html','konto-loeschen.html','delete-account.html','support.html','favicon.png','apple-touch-icon.png','icon-192.png','icon-512.png'):shutil.copy(W+'/'+f,'www/')
shutil.copytree(W+'/img','www/img',ignore=shutil.ignore_patterns('ex-overhead_tri*'))
v='node_modules/@mediapipe/tasks-vision/'
shutil.copy(v+'vision_bundle.mjs','www/mp/');shutil.copytree(v+'wasm','www/mp/wasm')
if os.path.exists('mp/pose_lite.task'):shutil.copy('mp/pose_lite.task','www/mp/')
if os.path.exists('mp/pose.task'):shutil.copy('mp/pose.task','www/mp/')
elif os.environ.get('CI'):sys.exit('mp/pose.task fehlt')
else:print('Hinweis: mp/pose.task fehlt, wird beim Bauen in der Cloud geladen')
t=sum(os.path.getsize(os.path.join(d,f)) for d,_,F in os.walk('www') for f in F)
print('www fertig:','TEST (nur lokal)' if test else 'ECHTE APP',round(t/1e6),'MB')
