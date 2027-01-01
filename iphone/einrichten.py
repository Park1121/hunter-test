"""Einmal nach 'cap add ios': Berechtigungen, Symbol, Startbild, Health, Datenschutz-Angaben. Mehrfach ausfuehrbar."""
import plistlib,re,os,shutil,subprocess,sys
A='ios/App/App/';p=A+'Info.plist';d=plistlib.load(open(p,'rb'))
T={'en':{'NSCameraUsageDescription':'The camera counts your push-ups, squats and planks. The picture stays on your iPhone and is not saved.',
 'NSPhotoLibraryAddUsageDescription':'Saves your workout picture to your photos when you choose to.',
 'NSPhotoLibraryUsageDescription':'Choose a photo for your player profile.',
 'NSHealthShareUsageDescription':'Reads your runs, rides, swims, walks and weight so they count for goals, records and duels.',
 'NSHealthUpdateUsageDescription':'The app does not write to Apple Health.'},
'de':{'NSCameraUsageDescription':'Die Kamera zählt deine Liegestütze, Kniebeugen und Planks. Das Bild bleibt auf deinem iPhone und wird nicht gespeichert.',
 'NSPhotoLibraryAddUsageDescription':'Sichert dein Trainingsbild in deinen Fotos, wenn du das willst.',
 'NSPhotoLibraryUsageDescription':'Wähle ein Foto für dein Spielerprofil.',
 'NSHealthShareUsageDescription':'Liest deine Läufe, Radfahrten, Schwimmen, Spaziergänge und dein Gewicht, damit sie für Ziele, Rekorde und Duelle zählen.',
 'NSHealthUpdateUsageDescription':'Die App schreibt nichts in Apple Health.'},
'ko':{'NSCameraUsageDescription':'카메라로 푸시업, 스쿼트, 플랭크를 셉니다. 영상은 iPhone에만 있고 저장되지 않습니다.',
 'NSPhotoLibraryAddUsageDescription':'원할 때 운동 이미지를 사진에 저장해요.',
 'NSPhotoLibraryUsageDescription':'플레이어 프로필에 쓸 사진을 고르세요.',
 'NSHealthShareUsageDescription':'달리기, 자전거, 수영, 걷기와 체중을 읽어 목표, 기록, 대결에 반영합니다.',
 'NSHealthUpdateUsageDescription':'이 앱은 Apple 건강에 아무것도 기록하지 않습니다.'}}
d.update(T['en']);d.update({'ITSAppUsesNonExemptEncryption':False,'CFBundleLocalizations':['de','en','ko'],'UIRequiredDeviceCapabilities':['arm64'],
 'UISupportedInterfaceOrientations':['UIInterfaceOrientationPortrait'],'UIUserInterfaceStyle':'Dark'});d.pop('UISupportedInterfaceOrientations~ipad',None)
plistlib.dump(d,open(p,'wb'))
for l in('en','de','ko'):
    os.makedirs(A+l+'.lproj',exist_ok=True)
    open(A+l+'.lproj/InfoPlist.strings','w',encoding='utf-8').write(''.join('"%s" = "%s";\n'%x for x in T[l].items()))
plistlib.dump({'com.apple.developer.healthkit':True},open(A+'App.entitlements','wb'))
C=lambda t:{'NSPrivacyCollectedDataType':'NSPrivacyCollectedDataType'+t,'NSPrivacyCollectedDataTypeLinked':True,'NSPrivacyCollectedDataTypeTracking':False,'NSPrivacyCollectedDataTypePurposes':['NSPrivacyCollectedDataTypePurposeAppFunctionality']}
plistlib.dump({'NSPrivacyTracking':False,'NSPrivacyTrackingDomains':[],
 'NSPrivacyCollectedDataTypes':[C(t) for t in('EmailAddress','UserID','Fitness','PurchaseHistory','GameplayContent','PhotosorVideos','OtherUserContent')],
 'NSPrivacyAccessedAPITypes':[{'NSPrivacyAccessedAPIType':'NSPrivacyAccessedAPICategoryUserDefaults','NSPrivacyAccessedAPITypeReasons':['CA92.1']},{'NSPrivacyAccessedAPIType':'NSPrivacyAccessedAPICategoryFileTimestamp','NSPrivacyAccessedAPITypeReasons':['C617.1']}]},open(A+'PrivacyInfo.xcprivacy','wb'))
# Xcode-Projekt
q='ios/App/App.xcodeproj/project.pbxproj';s=open(q).read()
s=s.replace('TARGETED_DEVICE_FAMILY = "1,2";','TARGETED_DEVICE_FAMILY = 1;')
if 'InfoPlist.strings' not in s:
    I=['A1C0DE00000000000000000%d'%i for i in range(8)]
    def one(pat,add,after=True):
        global s
        m=list(re.finditer(pat,s));assert len(m)>=1,pat;m=m[0];s=s[:m.end()]+add+s[m.end():]
    one(r'/\* Begin PBXBuildFile section \*/\n','\t\t%s /* InfoPlist.strings in Resources */ = {isa = PBXBuildFile; fileRef = %s /* InfoPlist.strings */; };\n\t\t%s /* PrivacyInfo.xcprivacy in Resources */ = {isa = PBXBuildFile; fileRef = %s /* PrivacyInfo.xcprivacy */; };\n'%(I[0],I[1],I[2],I[3]))
    one(r'/\* Begin PBXFileReference section \*/\n',''.join('\t\t%s /* %s */ = {isa = PBXFileReference; lastKnownFileType = text.plist.strings; name = %s; path = %s.lproj/InfoPlist.strings; sourceTree = "<group>"; };\n'%(I[4+i],l,l,l) for i,l in enumerate(('en','de','ko')))+'\t\t%s /* PrivacyInfo.xcprivacy */ = {isa = PBXFileReference; lastKnownFileType = text.xml; path = PrivacyInfo.xcprivacy; sourceTree = "<group>"; };\n\t\t%s /* App.entitlements */ = {isa = PBXFileReference; lastKnownFileType = text.plist.entitlements; path = App.entitlements; sourceTree = "<group>"; };\n'%(I[3],I[7]))
    one(r'/\* Begin PBXVariantGroup section \*/\n','\t\t%s /* InfoPlist.strings */ = {\n\t\t\tisa = PBXVariantGroup;\n\t\t\tchildren = (\n%s\t\t\t);\n\t\t\tname = InfoPlist.strings;\n\t\t\tsourceTree = "<group>";\n\t\t};\n'%(I[1],''.join('\t\t\t\t%s /* %s */,\n'%(I[4+i],l) for i,l in enumerate(('en','de','ko')))))
    m=re.search(r'([0-9A-F]{24}) /\* Info\.plist \*/,\n',s);s=s[:m.end()]+''.join('\t\t\t\t%s /* %s */,\n'%x for x in((I[1],'InfoPlist.strings'),(I[3],'PrivacyInfo.xcprivacy'),(I[7],'App.entitlements')))+s[m.end():]
    m=re.search(r'isa = PBXResourcesBuildPhase;.*?files = \(\n',s,re.S);s=s[:m.end()]+'\t\t\t\t%s /* InfoPlist.strings in Resources */,\n\t\t\t\t%s /* PrivacyInfo.xcprivacy in Resources */,\n'%(I[0],I[2])+s[m.end():]
    m=re.search(r'knownRegions = \(\n',s);s=s[:m.end()]+'\t\t\t\tde,\n\t\t\t\tko,\n'+s[m.end():]
    n=s.count('INFOPLIST_FILE = App/Info.plist;');assert n==2,n
    s=s.replace('INFOPLIST_FILE = App/Info.plist;','CODE_SIGN_ENTITLEMENTS = App/App.entitlements;\n\t\t\t\tINFOPLIST_FILE = App/Info.plist;')
open(q,'w').write(s)
# Symbol ohne Transparenz und ruhiges Startbild
W=os.environ.get('WEBAPP') or('..' if os.path.exists('../index.html') else '/home/claude/hunter-test')
if shutil.which('convert'):
    subprocess.check_call(['convert',W+'/appstore-icon-1024.png','-background','#04060f','-alpha','remove','-alpha','off',A+'Assets.xcassets/AppIcon.appiconset/AppIcon-512@2x.png'])
    subprocess.check_call(['convert','-size','2732x2732','xc:#04060f','(',W+'/appstore-icon-1024.png','-resize','420x420','(','+clone','-alpha','extract','-fill','black','-colorize','100','-fill','white','-draw','roundrectangle 0,0 419,419 96,96',')','-alpha','off','-compose','CopyOpacity','-composite',')','-gravity','center','-compose','over','-composite','-depth','8',A+'Assets.xcassets/Splash.imageset/splash-2732x2732.png'])
    for x in('-1','-2'):shutil.copy(A+'Assets.xcassets/Splash.imageset/splash-2732x2732.png',A+'Assets.xcassets/Splash.imageset/splash-2732x2732%s.png'%x)
print('eingerichtet')
