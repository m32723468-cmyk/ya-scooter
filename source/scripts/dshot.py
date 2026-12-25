from playwright.sync_api import sync_playwright
import os
os.makedirs('dk',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    c=b.new_context(viewport={'width':1440,'height':900},device_scale_factor=1.5);pg=c.new_page();er=[]
    pg.on('pageerror',lambda e:er.append(str(e)));pg.on('console',lambda m:m.type=='error' and er.append(m.text))
    pg.goto('http://localhost:8123/');pg.wait_for_timeout(2500)
    s=lambda n:pg.screenshot(path=f'dk/{n}.png')
    s('hero');pg.click('#road button:nth-child(2)');pg.wait_for_timeout(2200);s('hero2');pg.click('#road button:nth-child(3)');pg.wait_for_timeout(2200);s('hero3')
    def at(sel,off=0,w=1800):pg.evaluate(f"window.scrollTo({{top:document.querySelector('{sel}').getBoundingClientRect().top+scrollY+{off},behavior:'instant'}})");pg.wait_for_timeout(w)
    at('.cards',-20);s('cards');at('#about',0,2600);s('about');at('.f2',-60,2600);s('story');at('#why',0);s('why1');pg.click('.reason:nth-child(4) button');pg.wait_for_timeout(1500);s('why4')
    at('#gallery',0);s('gallery');at('#contact',0);s('contact');at('footer',0);s('foot')
    pg.click('.card.kick .btn');pg.wait_for_timeout(1200);s('dlg')
    c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True);pg=c.new_page();pg.goto('http://localhost:8123/');pg.wait_for_timeout(2500)
    s('m_hero');at('.card.kick',-72);s('m_card');at('#about',0,2600);s('m_about');at('#contact',0);s('m_contact');at('#why',0);s('m_why')
    print(er,pg.evaluate('document.documentElement.scrollWidth'))
