// Draws the link preview images of the tract designs for tools/link_previews.py. Unlike the site's other previews (a printed
// sheet on a desk), the design fills the picture edge to edge and the whole title shows (Daniel 2026-12-26: "KILLS!" was cut off).
//   node tract_previews.js <docs folder>     jobs on stdin: [{"path": "/tract/comic/index.html", "out": "/…/x.jpg"}]
// Each page is opened in a window the shape of the picture, with the few rules below for that shape. A new design needs its own
// line here. Changing this file redraws only the tracts' pictures.
const fs = require('fs'), http = require('http'), path = require('path');
const { chromium } = require('playwright');
const W = 800, H = 420, SCALE = 1.5;   // 1200 x 630
const SHAPE = {
  poster: 'header{height:420px;min-height:0;padding:0 24px 18px!important}h1{margin:0}h1 a{display:flex;justify-content:space-between;transform:scaleY(1.45);transform-origin:0 0;margin-top:-8px}h1 span{font-size:157px!important;line-height:1.2}header p{font-size:32px}header p+p{font-size:21px;margin-top:2px}',
  mountain: 'header{height:420px;min-height:0;padding:14px 20px 12px}.scene{inset:auto 0 -150px;height:570px}h1{font-size:128px;line-height:1.05;padding:0;white-space:nowrap}h1 span{display:inline}header p{font-size:23px}',
  scroll: '.roll{max-width:none;padding:12px 10px 0}.rod{height:44px}.skin{margin:0 22px}.text{max-width:none;padding:0}.start{min-height:0;height:362px;padding:0;gap:4px}.name{font-size:104px;line-height:1.15}h1{font-size:94px;line-height:1}h1 span{display:inline}.start p{font-size:21px}',
  cards: '.first{height:420px;min-height:0;padding:0 44px;gap:18px}h1{font-size:142px;line-height:.95}.first p{font-size:24px}.first p+p{font-size:19px}.first .in{gap:4px}',
  list: 'header{padding:18px 0 0}.w{padding:0 36px;max-width:none}h1{font-size:158px;margin-bottom:22px}header p{font-size:26px}header p+p{font-size:20px}.all,main,footer{display:none}',
  newspaper: '.pg{height:420px;padding:16px 30px;overflow:hidden}header{padding:20px 0 24px}h1{font-size:168px;line-height:.86;padding-bottom:.13em}h1 span{display:block!important}header p{font-size:27px}header p+p{font-size:19px;margin-top:2px}main{display:none}',
  stone: 'body{padding:14px 40px 0!important}header{height:460px;min-height:0!important;max-width:none!important;gap:12px!important;padding:26px 30px 60px!important;border-radius:50% 50% 0 0/34% 34% 0 0!important}h1{font-size:138px;line-height:.95}header p{font-size:23px}header p+p{font-size:18px;margin-top:2px}',
  road: 'header{height:420px;min-height:0;padding:20px 0 0}.gan{max-width:660px}.brd{padding:16px 16px 14px}h1{font-size:126px;line-height:.95}header p{font-size:23px;margin-top:2px}header p+p{font-size:18px}.gan:before,.gan:after{top:-30px;bottom:-60px}',
  neon: 'header{height:420px;min-height:0;padding:0 18px;gap:14px}h1{font-size:150px;line-height:1.02}header p{font-size:24px}header p+p{font-size:18px;margin-top:2px}h1 span{animation:none!important}main{visibility:hidden}',
  letter: 'body{padding:0;--l:36px}header.sheet{max-width:none;margin:0;transform:none!important}.in{padding:0 30px 0 84px!important;min-height:0!important;height:440px}h1{font-size:150px;height:324px;padding:14px 0 6px}header p{font-size:27px}header p+p{font-size:21px}',
  chat: 'body{padding:0;background:#fff}main{visibility:hidden}.ph{max-width:none;margin:0;border-radius:0;box-shadow:none}.bar{padding:6px 0 5px}.av{width:38px;height:38px}.av svg{width:21px}.th{padding:12px 30px}h1{margin-bottom:0}h1 span{font-size:112px}.first{position:absolute;left:30px;top:236px;max-width:320px}.first p{max-width:none!important;font-size:22px!important}.first p+p{font-size:18px!important}',
  comic: 'body{padding:8px}header{height:404px!important;min-height:0;padding:0}.pow{position:absolute;inset:4px 40px 46px;width:auto!important;margin:0;padding:0!important}h1{font-size:158px;line-height:.86;-webkit-text-stroke-width:16px;transform:rotate(-5deg)}.cap{position:absolute;bottom:10px;left:50%;transform:translateX(-50%);white-space:nowrap;padding:5px 16px;font-size:22px}.cap p{display:inline-block}.cap p+p{font-size:17px;margin-left:9px}',
  blocks: 'header{height:420px;min-height:0;padding:24px 0 0}h1 span{display:inline-block}h1 span+span{margin:0 0 0 22px}h1 img{height:120px}.say{margin-top:20px;font-size:35px}.say p+p{font-size:24px}.land{height:440px;background-size:1466.7px 440px;bottom:-216px}.sun{top:180px;right:60px}.cl{height:150px}.bar{display:none}',
  portal: 'header{height:420px;min-height:0;padding:0 0 66px;gap:0}.po{width:800px;height:330px;aspect-ratio:auto}.portal{inset:auto;width:640px;height:640px;top:-150px;left:80px}h1{font-size:172px;line-height:.86;-webkit-text-stroke-width:21px;white-space:nowrap}h1 span{display:block}.say{position:absolute;bottom:10px;padding:6px 26px;font-size:24px}.say p+p{font-size:17px}',
  dinosaurs: 'header{height:420px;min-height:0;padding:20px 0 0;background:radial-gradient(circle at 86% 47%,#fff3b8 0 46px,#ffe08a 47px 48px,#ffd98a00 200px),linear-gradient(#f7cf7a,#fbe3a4 60%)}h1{font-size:88px;white-space:nowrap}h1 span{display:inline-block;padding:0 6px}.say{font-size:26px;margin-top:6px}.say p+p{font-size:18px}.scene{--k:300px;bottom:-60px}',
  horses: 'header{height:420px;min-height:0;padding:8px 0 0}h1{font-size:124px;line-height:1;white-space:nowrap}h1 span{display:inline-block;padding:0 10px}.say{font-size:26px;margin-top:0}.say p+p{font-size:18px}.scene{--k:330px;left:48%;bottom:-92px}',
  spy: 'header{height:420px;min-height:0;padding:32px 0 12px}.file{width:740px;height:366px;gap:26px;padding:10px}h1{font-size:104px;white-space:nowrap;transform:rotate(-4deg);border-width:9px}h1 span{display:inline-block;padding:0 6px}.say{font-size:21px;padding:14px 26px 10px;max-width:none}.say p+p{font-size:16px}.o1{width:130px;right:0;bottom:-26px}.o2{width:120px;left:8px;bottom:10px}',
  stage: 'header{height:420px;min-height:0;padding:14px 0 0}h1{font-size:136px;line-height:.88}h1 span{display:block}.say{font-size:22px;margin-top:4px}.say p+p{font-size:16px}.scene{--k:400px;bottom:-40px}.mid{display:none}.wide{display:inline}',
  revelation: 'header{height:420px;min-height:0;padding:12px 0 0}h1{font-size:128px;line-height:.92}h1 span{display:inline-block;padding:0 .08em}.say{font-size:20px;margin-top:4px;padding:3px 12px 4px}.say p+p{font-size:15px}.scene{--k:350px;bottom:-60px}',
  ark: 'header{height:420px;min-height:0;padding:22px 0 0}h1{font-size:86px;line-height:1.1;white-space:nowrap}h1 span{display:inline-block;padding:0 .1em}.say{font-size:20px;margin-top:4px;padding:3px 12px 4px}.say p+p{font-size:15px}.scene{--k:380px;bottom:-60px}',
  temple: 'header{height:420px;min-height:0;padding:4px 0 0}h1{font-size:104px;line-height:1.05;white-space:nowrap}h1 span{display:inline-block;padding:0 .1em}.say{font-size:20px;margin-top:0;padding:6px 14px 7px}.say p+p{font-size:15px}.scene{--k:345px;bottom:-54px}',
  wilderness: 'header{height:420px;min-height:0;padding:0}h1{font-size:114px;line-height:.96;white-space:nowrap}h1 span{display:inline-block;padding:0 .1em}.say{font-size:20px;margin-top:0;padding:4px 14px 5px}.say p+p{font-size:15px}.scene{--k:345px;bottom:-10px}',
  sodom: 'header{height:420px;min-height:0;padding:26px 0 0}h1{font-size:94px;line-height:1;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:20px;margin-top:10px;padding:4px 16px 5px}.say p+p{font-size:15px}.scene{--k:400px;bottom:-6px}',
  eden: 'header{height:420px;min-height:0;padding:16px 0 0}h1{font-size:88px;line-height:1;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:19px;margin-top:6px;padding:3px 14px 5px}.say p+p{font-size:14px}.scene{--k:320px;bottom:-6px}',
  babel: 'header{height:420px;min-height:0;padding:20px 0 0}h1{font-size:92px;line-height:1;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:18px;margin-top:8px;padding:3px 14px 5px}.say p+p{font-size:13px}.scene{--k:262px}',
  goliath: 'header{height:420px;min-height:0;padding:6px 0 0}h1{font-size:128px;line-height:.95;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:19px;margin-top:0;padding:7px 20px 8px}.say p+p{font-size:14px}.scene{--k:300px}',
  spirits: 'header{height:420px;min-height:0;padding:20px 0 0}h1{font-size:74px;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.ins{padding:6px 18px 8px}.say{font-size:18px;margin-top:0}.say p+p{font-size:13px}.scene{height:600px;top:auto;bottom:-14px}',
  code: 'header{height:420px;min-height:0;padding:10px 0 0}h1{font-size:122px;line-height:1;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:16px;margin-top:0;padding:3px 14px 4px}.say p+p{font-size:12px}.rain{animation:none}.scene{--k:400px;bottom:-104px}',
  soap: 'header{height:420px;min-height:0;padding:112px 0 0}.hang{--k:130px}h1{font-size:86px;white-space:nowrap}h1 span{display:inline-block;padding:0 .1em}.say{font-size:16px;margin-top:34px;padding:5px 14px 4px}.say p+p{font-size:12px}.scene{--k:96px;bottom:-26px}',
  masks: 'header{height:420px;min-height:0;padding:50px 0 0}.top{--k:52px}.side{width:150px}h1{font-size:104px;line-height:.95;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:19px;margin-top:0;padding:3px 14px 5px}.say p+p{font-size:13px}.scene{--k:272px;bottom:-12px}',
  noir: 'header{height:420px;min-height:0;padding:38px 0 0}.blind{height:30px}h1{font-size:118px;line-height:1;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:0;padding:3px 14px 4px}.say p+p{font-size:12px}.scene{--k:330px;bottom:-10px}',
  clock: 'header{height:420px;min-height:0;padding:10px 0 0}h1{font-size:112px;line-height:1;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:16px;margin-top:0;padding:2px 14px 3px}.say p+p{font-size:12px}.scene{--k:334px;bottom:-6px}',
  bats: 'header{height:420px;min-height:0;padding:22px 0 0}.beam{top:8px;width:780px;height:206px;margin-left:-390px}h1{font-size:128px;line-height:.95;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:19px;margin-top:-4px}.say p+p{font-size:13px}.scene{--k:330px;bottom:-8px}',
  stripes: 'header{height:420px;min-height:0;padding:12px 0 0}h1{font-size:128px;line-height:.9;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:16px;margin-top:8px;padding:2px 12px 4px;border-width:4px}.say p+p{font-size:12px}.scene{--k:256px;bottom:-6px}',
  lanes: 'header{height:420px;min-height:0;padding:16px 0 0}h1{font-size:92px;line-height:1;white-space:nowrap;padding:.1em .5em .16em}h1 span{display:inline-block;padding:0 .1em}.say{font-size:17px;margin-top:22px;padding:3px 12px 4px}.say p+p{font-size:12px}.scene{--k:238px;bottom:-4px}',
  ducts: 'header{height:420px;min-height:0;padding:16px 0 0}h1{font-size:112px;line-height:1;white-space:nowrap;padding:.04em .16em .08em}h1 span{display:inline-block;padding:0 .1em}.say{font-size:17px;margin-top:16px;padding:3px 12px 4px}.say p+p{font-size:12px}.scene{--k:210px;bottom:-4px}',
  desert: 'header{height:420px;min-height:0;padding:0}h1{font-size:112px;line-height:1.1;white-space:nowrap;margin-top:14px;transform:rotate(-2deg)}h1 span{display:inline-block!important;padding:0 .06em}.say{font-size:18px;margin-top:2px;padding:5px 16px 6px}.say p+p{font-size:12px}.scene{--k:290px;bottom:-4px}',
  slime: 'header{height:420px;min-height:0;padding:56px 0 0}h1{font-size:92px;line-height:1;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:8px;padding:3px 12px 4px}.say p+p{font-size:12px}.drip{--k:80px}.scene{--k:228px;bottom:-4px}',
  circus: 'header{height:420px;min-height:0;padding:22px 0 0}h1{font-size:88px;line-height:1;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:8px;padding:3px 12px 4px}.say p+p{font-size:12px}.scene{--k:262px;bottom:-4px}',
  shark: 'header{height:420px;min-height:0;padding:20px 0 0}h1{font-size:84px;line-height:1;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:10px;padding:3px 12px 4px}.say p+p{font-size:12px}.scene{--k:330px;bottom:-4px}',
  sword: 'header{height:420px;min-height:0;padding:12px 0 0}h1{font-size:138px;line-height:.9;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:8px;padding:3px 12px 4px}.say p+p{font-size:12px}.scene{--k:290px;bottom:-34px}',
  submarine: 'header{height:420px;min-height:0;padding:14px 0 0}h1{font-size:104px;line-height:1;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:4px;padding:3px 12px 4px}.say p+p{font-size:12px}.scene{--k:350px;bottom:-60px}',
  swing: 'header{height:420px;min-height:0;padding:14px 0 0}h1{font-size:122px;line-height:.95;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:10px;padding:3px 12px 4px}.say p+p{font-size:12px}.scene{--k:290px;bottom:-4px}',
  garland: 'header{height:420px;min-height:0;padding:10px 0 0}h1{font-size:106px;line-height:.86;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:12px;padding:3px 12px 4px}.say p+p{font-size:12px}.scene{--k:310px;bottom:-8px}',
  camp: 'header{height:420px;min-height:0;padding:16px 0 0}h1{font-size:92px;line-height:1;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:8px;padding:6px 18px 7px}.say p+p{font-size:12px}.scene{--k:300px;bottom:-14px}',
  coin: 'header{height:420px;min-height:0;padding:16px 0 0}h1{font-size:128px;line-height:.82;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:10px;padding:3px 12px 4px}.say p+p{font-size:12px}.scene{--k:330px;bottom:-14px}',
  radio: 'header{height:420px;min-height:0;padding:14px 0 0}h1{font-size:88px;line-height:1.05;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:8px;padding:3px 12px 4px}.say p+p{font-size:12px}.scene{--k:300px;bottom:-18px}',
  ward: 'header{height:420px;min-height:0;padding:14px 0 0}h1{font-size:92px;line-height:1;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:6px;padding:3px 12px 4px}.say p+p{font-size:12px}.scene{--k:300px;bottom:-14px}',
  arcade: 'header{height:420px;min-height:0;padding:22px 0 0}h1{font-size:58px;line-height:1.2;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:12px;padding:3px 12px 4px}.say p+p{font-size:12px}.scene{--k:330px;bottom:-14px}',
  diner: 'header{height:420px;min-height:0;padding:14px 0 0}h1{font-size:84px;line-height:1.05;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:10px;padding:3px 12px 4px}.say p+p{font-size:12px}.scene{--k:300px;bottom:-18px}',
  levels: 'header{height:420px;min-height:0;padding:14px 0 0}h1{font-size:104px;line-height:.98;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:6px;padding:3px 12px 4px}.say p+p{font-size:12px}.scene{--k:270px;bottom:-4px}',
  camper: 'header{height:420px;min-height:0;padding:16px 0 0}h1{font-size:88px;line-height:1.02;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:12px;padding:3px 12px 4px}.say p+p{font-size:12px}.scene{--k:300px;bottom:-14px}',
  midnight: 'header{height:420px;min-height:0;padding:6px 0 0}h1{font-size:124px;line-height:1.05;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:4px;padding:3px 12px 4px}.say p+p{font-size:12px}.scene{--k:290px;bottom:-60px}',
  toon: 'header{height:420px;min-height:0;padding:14px 0 0}h1{font-size:84px;line-height:1.05;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:10px;padding:3px 12px 4px}.say p+p{font-size:12px}.scene{--k:290px;bottom:-14px}',
  jerusalem: 'header{height:420px;min-height:0;padding:12px 0 0}h1{font-size:92px;line-height:1.02;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:10px;padding:3px 12px 4px}.say p+p{font-size:13px}.scene{--k:300px;bottom:-14px}',
  daniel2: 'header{height:420px;min-height:0;padding:12px 0 0}h1{font-size:76px;line-height:1.1;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:8px;padding:3px 12px 4px}.say p+p{font-size:13px}.scene{--k:262px;bottom:-14px}',
  daniel7: 'header{height:420px;min-height:0;padding:12px 0 0}h1{font-size:80px;line-height:1.05;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:10px;padding:3px 12px 4px}.say p+p{font-size:13px}.scene{--k:300px;bottom:-14px}',
  ezekiel10: 'header{height:420px;min-height:0;padding:10px 0 0}h1{font-size:92px;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:4px;padding:2px 14px 3px}.say p+p{font-size:13px}.scene{--k:270px}.one{display:none}.four{display:inline}',
  redsea: 'header{height:420px;min-height:0;padding:12px 0 0}h1{font-size:76px;line-height:1.05;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:10px;padding:3px 12px 4px}.say p+p{font-size:13px}.scene{--k:300px;bottom:-50px}',
  writing: 'header{height:420px;min-height:0;padding:12px 0 0}h1{font-size:80px;line-height:1.02;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:8px;padding:3px 12px 4px}.say p+p{font-size:13px}.scene{--k:272px;bottom:-14px}',
  carmel: 'header{height:420px;min-height:0;padding:10px 0 0}h1{font-size:104px;line-height:.92;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:6px;padding:3px 12px 4px}.say p+p{font-size:13px}.scene{--k:300px;bottom:-14px}',
  plagues: 'header{height:420px;min-height:0;padding:12px 0 0}h1{font-size:64px;line-height:1.1;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:8px;padding:3px 12px 4px}.say p+p{font-size:13px}.scene{--k:300px;bottom:-24px}',
  passover: 'header{height:420px;min-height:0;padding:12px 0 0}h1{font-size:68px;line-height:1.1;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:8px;padding:3px 12px 4px}.say p+p{font-size:13px}.scene{--k:300px;bottom:-14px}',
  bush: 'header{height:420px;min-height:0;padding:12px 0 0}h1{font-size:88px;line-height:1;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:14px;padding:3px 12px 4px}.say p+p{font-size:13px}.scene{--k:300px;bottom:-14px}',
  sinai: 'header{height:420px;min-height:0;padding:8px 0 0}h1{font-size:122px;line-height:.86;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:12px;padding:3px 12px 4px}.say p+p{font-size:13px}.scene{--k:300px;bottom:-14px}',
  korah: 'header{height:420px;min-height:0;padding:12px 0 0}h1{font-size:66px;line-height:1.1;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:8px;padding:3px 12px 4px}.say p+p{font-size:13px}.scene{--k:300px;bottom:-30px}',
  serpent: 'header{height:420px;min-height:0;padding:12px 0 0}h1{font-size:66px;line-height:1.15;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:6px;padding:3px 12px 4px}.say p+p{font-size:13px}.scene{--k:300px;bottom:-30px}',
  jericho: 'header{height:420px;min-height:0;padding:12px 0 0}h1{font-size:72px;line-height:1.05;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:8px;padding:3px 12px 4px}.say p+p{font-size:13px}.scene{--k:300px;bottom:-40px}',
  sunstill: 'header{height:420px;min-height:0;padding:12px 0 0}h1{font-size:78px;line-height:1;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:10px;padding:3px 12px 4px}.say p+p{font-size:13px}.scene{--k:300px;bottom:-24px}',
  samson: 'header{height:420px;min-height:0;padding:12px 0 0}h1{font-size:88px;line-height:1;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:10px;padding:3px 12px 4px}.say p+p{font-size:13px}.scene{--k:300px;bottom:-20px}',
  assyria: 'header{height:420px;min-height:0;padding:12px 0 0}h1{font-size:86px;line-height:1;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:10px;padding:3px 12px 4px}.say p+p{font-size:13px}.scene{--k:300px;bottom:-20px}',
  furnace: 'header{height:420px;min-height:0;padding:12px 0 0}h1{font-size:76px;line-height:1.05;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:8px;padding:3px 12px 4px}.say p+p{font-size:13px}.scene{--k:300px;bottom:-14px}',
  bones: 'header{height:420px;min-height:0;padding:12px 0 0}h1{font-size:84px;line-height:1.05;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:8px;padding:3px 12px 4px}.say p+p{font-size:13px}.scene{--k:300px;bottom:-14px}',
  jonah: 'header{height:420px;min-height:0;padding:12px 0 0}h1{font-size:88px;line-height:1.05;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:8px;padding:3px 12px 4px}.say p+p{font-size:13px}.scene{--k:300px;bottom:-14px}',
  crucifixion: 'header{height:420px;min-height:0;padding:12px 0 0}h1{font-size:88px;line-height:1.05;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:8px;padding:3px 12px 4px}.say p+p{font-size:13px}.scene{--k:300px;bottom:-14px}',
  tomb: 'header{height:420px;min-height:0;padding:12px 0 0}h1{font-size:84px;line-height:1.05;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:8px;padding:3px 12px 4px}.say p+p{font-size:13px}.scene{--k:300px;bottom:-14px}',
  ananias: 'header{height:420px;min-height:0;padding:12px 0 0}h1{font-size:76px;line-height:1.05;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:16px;margin-top:8px;padding:3px 12px 4px}.say p+p{font-size:12px}.scene{--k:300px;bottom:-14px}',
  whitethrone: 'header{height:420px;min-height:0;padding:12px 0 0}h1{font-size:78px;line-height:1.05;white-space:nowrap}h1 span{display:inline-block;padding:0 .08em}.say{font-size:17px;margin-top:8px;padding:3px 12px 4px}.say p+p{font-size:13px}.scene{--k:300px;bottom:-14px}',
};
// The card of the list page, /tracts/: five of the designs as phone screens (Daniel 2026-12-26; he keeps adding designs, so it
// doesn't try to show them all). They were chosen by hand to look as different from one another as possible side by side.
const FIVE = ['poster', 'mountain', 'road', 'neon', 'comic'];
const five = `<!DOCTYPE html><style>body{margin:0;background:#dfe8f4;overflow:hidden}div{display:flex;gap:14.67px;padding:0 20px}
img{display:block;width:140px;height:280px;margin-top:82px;border-radius:13.33px;box-shadow:0 0 0 3.33px #111,0 6.67px 17.33px #0006}img:nth-child(even){margin-top:55px}</style>
<div>${FIVE.map(n => `<img src="/tract/${n}/look.jpg">`).join('')}</div>`;
const TYPES = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.jpg': 'image/jpeg', '.png': 'image/png', '.svg': 'image/svg+xml' };
(async () => {
  const docs = path.resolve(process.argv[2]), jobs = JSON.parse(fs.readFileSync(0, 'utf8')), failed = [];
  const server = http.createServer((q, r) => {
    const f = path.join(docs, decodeURIComponent(q.url.split('?')[0]));
    if (q.url === '/five') { r.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' }); return r.end(five); }
    if (!f.startsWith(docs + path.sep) || !fs.existsSync(f) || !fs.statSync(f).isFile()) { r.writeHead(404); return r.end(); }
    r.writeHead(200, { 'Content-Type': TYPES[path.extname(f).toLowerCase()] || 'application/octet-stream' });
    fs.createReadStream(f).pipe(r);
  });
  await new Promise(ok => server.listen(0, '127.0.0.1', ok));
  const browser = await chromium.launch({ args: ['--font-render-hinting=none', '--disable-lcd-text'] });
  const context = await browser.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: SCALE, reducedMotion: 'reduce' });
  await Promise.all(jobs.map(async job => {
    const name = job.path.split('/')[2], page = await context.newPage();
    try {
      if (job.path === '/tracts/index.html') {
        await page.goto(`http://127.0.0.1:${server.address().port}/five`, { waitUntil: 'load' });
        if (await page.evaluate(() => [...document.images].some(i => !i.naturalWidth))) throw new Error('a look.jpg is missing');
        await page.screenshot({ path: job.out, type: 'jpeg', quality: 86 });
        return;
      }
      if (!SHAPE[name]) throw new Error('no line for this design in tract_previews.js');
      await page.goto(`http://127.0.0.1:${server.address().port}${job.path}`, { waitUntil: 'load' });
      await page.addStyleTag({ content: '::-webkit-scrollbar{display:none}a{text-decoration-line:none!important}' + SHAPE[name] });
      const wrong = await page.evaluate(async () => {
        await document.fonts.ready;
        const h = document.querySelector('h1'), font = getComputedStyle(h).fontFamily.split(',')[0];
        if (!(await document.fonts.load(`${getComputedStyle(h).fontWeight} 40px ${font}`)).length) return 'the font did not load';
        await new Promise(ok => requestAnimationFrame(() => requestAnimationFrame(ok)));
        for (const s of [...h.querySelectorAll('span'), ...document.querySelectorAll('p')].slice(0, 4)) {
          const g = document.createRange(); g.selectNodeContents(s); const b = g.getBoundingClientRect();
          if (b.left < 0 || b.right > innerWidth || b.bottom > innerHeight + 4) return `"${s.textContent}" runs off the picture`;
        }
      });
      if (wrong) throw new Error(wrong);
      await page.screenshot({ path: job.out, type: 'jpeg', quality: 86, animations: 'disabled' });
    } catch (e) { failed.push(`${job.path}: ${e.message.split('\n')[0]}`); }
  }));
  await browser.close(); server.close();
  console.log(`drawn ${jobs.length - failed.length} of ${jobs.length} tracts`);
  if (failed.length) { console.error('Not drawn:\n' + failed.join('\n')); process.exit(1); }
})();
