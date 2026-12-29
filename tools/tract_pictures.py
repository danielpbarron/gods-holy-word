"""The pictures on docs/tracts/: look.jpg in each design's folder, the top of the page on a phone. Run by hand (not by cachebust.py)
when a design's look changes, with the names of the designs, or none for all. The QR codes are drawn by tools/tract_codes.py. Needs the node Playwright."""
import json, os, subprocess, sys
D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'tract'))
NAMES = ['poster', 'mountain', 'scroll', 'cards', 'list', 'newspaper', 'stone', 'road', 'neon', 'letter', 'chat', 'comic', 'blocks', 'portal', 'dinosaurs', 'horses', 'spy', 'stage', 'revelation', 'ark', 'temple', 'wilderness', 'sodom', 'eden', 'babel', 'goliath', 'spirits', 'ezekiel10', 'code', 'soap', 'masks', 'noir', 'clock', 'bats', 'stripes', 'lanes', 'ducts', 'desert', 'slime', 'circus', 'shark', 'sword', 'submarine', 'swing', 'garland', 'camp', 'coin', 'radio', 'ward', 'arcade', 'diner', 'levels', 'camper', 'midnight', 'toon', 'jerusalem', 'daniel7', 'daniel2', 'redsea', 'writing', 'carmel', 'plagues', 'passover', 'bush', 'sinai', 'korah', 'serpent', 'jericho', 'sunstill', 'samson', 'assyria', 'furnace', 'bones', 'jonah', 'crucifixion', 'tomb', 'ananias', 'whitethrone']
SHOOT = """
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const j=JSON.parse(fs.readFileSync(0,'utf8')),b=await chromium.launch();
const c=await b.newContext({viewport:{width:390,height:780},deviceScaleFactor:1.6});
await Promise.all(j.map(async([out,f])=>{const p=await c.newPage();await p.goto('file://'+f);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);await p.screenshot({path:out,type:'jpeg',quality:82})}));
await b.close()})()
"""
if __name__ == '__main__':
    subprocess.run(['node', '-e', SHOOT], input=json.dumps([(f'{D}/{n}/look.jpg', f'{D}/{n}/index.html') for n in sys.argv[1:] or NAMES]), text=True, check=True)
