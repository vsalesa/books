from pathlib import Path
import io, math, random, subprocess, zipfile
import xml.etree.ElementTree as ET
import numpy as np
from PIL import Image, ImageFilter
W,H=720,1080
p=Path('lamina');p.mkdir(exist_ok=True)
rng=np.random.default_rng(832)
rr=random.Random(921)
yy,xx=np.mgrid[:H,:W]
def noise(k):
 a=rng.uniform(0,255,(k,k)).astype('uint8')
 return np.array(Image.fromarray(a).resize((W,H),Image.Resampling.BICUBIC)).astype(float)-127
n1,n2,n3=noise(8),noise(75),rng.normal(0,1.9,(H,W))
rad=np.hypot((xx-320)*.8,(yy-505)*.48)
paper=np.array([243.,234.,214.])+((n1*.061+n2*.026+n3 - np.maximum(0,rad-175)*.021)[:,:,None])
im=Image.fromarray(np.uint8(np.clip(paper,0,255))).convert('RGBA')
layers=[('Papel de fibra',im)]
def path(d,f='none',s='none',w=1,o=1):
 return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" opacity="{o}" stroke-linecap="round" stroke-linejoin="round"/>'
def svg(name,body,defs='',texture=0):
 f=p/(str(len(layers))+'.svg'); f.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{defs}</defs>{body}</svg>')
 op=f.with_suffix('.png')
 subprocess.run(['inkscape',str(f),'--export-filename='+str(op)],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
 a=np.array(Image.open(op).convert('RGBA'))
 if texture:
  alpha=a[:,:,3].astype(float)
  a[:,:,3]=np.clip(alpha*(1+(n2*.0015+n3*.013)*texture),0,255).astype('uint8')
  a[:,:,:3]=np.clip(a[:,:,:3].astype(float)+((n1*.037+n2*.045+n3*.52)*texture)[:,:,None],0,255).astype('uint8')
 layers.append((name,Image.fromarray(a)))
defs='<linearGradient id="wash" x1="0" x2="0.8" y1="0" y2="1" gradientUnits="objectBoundingBox"><stop stop-color="#817c69" stop-opacity=".05"/><stop offset="1" stop-color="#756951" stop-opacity=".35"/></linearGradient>'
body=path('M18 583 Q100 469 192 430 Q289 459 355 488 T683 539 Q718 586 682 635 T619 780 Q464 849 186 817 T44 694Z','url(#wash)')
for j in range(125):
 x=rr.uniform(10,704); y=rr.uniform(568,870); ln=rr.uniform(2,38)
 body+=path(f'M{x:.1f} {y:.1f} q{ln/2:.2f} {rr.uniform(-5,5):.2f} {ln:.2f} {rr.uniform(-4,7):.2f}',s='#554c40',w=rr.uniform(.35,1.05),o=rr.uniform(.06,.27))
for j in range(22):
 x=rr.uniform(28,220); y=rr.uniform(363,496)
 body+=path(f'M{x:.1f} {y:.1f} q-15 -13 -18 -29m18 29q5 -20 16 -22',s='#615e41',w=.72,o=.30)
body+=path('M60 567 Q143 542 245 515 Q282 525 325 572 L496 591 Q527 648 560 727 Q438 766 355 764 L152 727 Q115 686 60 567Z','#8c816e','#5c5346',1.8,.85)
body+=path('M61 567 Q140 554 244 515 L258 548 Q200 564 136 586Z','#b7a990','#695b49',1.5,.87)
body+=path('M134 587 Q178 577 258 548 Q255 565 279 579 T492 592M153 725 Q233 724 303 748 Q346 758 353 762M368 739 Q464 747 548 719',s='#514739',w=1.5,o=.55)
for j in range(26):
 y=585+j*5.45
 x=129+(y-585)*.45
 body+=path(f'M{x:.1f} {y:.1f} q88 -16 184 9t{max(90,208-(j*5)):.0f} 5',s='#504737',w=.68,o=rr.uniform(.09,.28))
svg('Aguada del camino y manta',body,defs,1.4)
body=''
for x,y,w,h in [(420,735,126,31),(239,686,50,16),(351,684,42,15),(560,785,105,22)]:
 for j in range(7):
  body+=f'<ellipse cx="{x}" cy="{y+j}" rx="{w-j*4}" ry="{h-j*1.7}" fill="#463828" opacity=".038"/>'
svg('Sombras de contacto',body,texture=1.7)
stone1='M206 662 Q209 646 225 643 L253 641 Q270 645 280 659 L275 679 Q249 691 218 682Z'
stone2='M313 652 Q321 632 342 628 L365 632 Q384 642 393 659 L380 673 L345 677 L316 666Z'
body=path('M227 659 C230 672 262 681 290 682 C322 686 334 656 355 659 C383 663 390 691 422 694 C449 699 467 685 452 668 C442 653 416 666 417 686 C421 710 445 714 465 699',s='#524337',w=4.8,o=.71)
body+=path('M227 657 C230 670 262 679 290 680 C322 684 334 654 355 657 C383 661 390 689 422 692',s='#bfac87',w=1.8,o=.9)
for d in [stone1,stone2]:
 body+=path(d,'#9b9280','#544b3d',1.9,.97)
body+=path('M208 663 Q232 668 282 658M314 650 Q350 655 379 645',s='#d6cbb0',w=2,o=.64)
for j in range(25):
 x=rr.uniform(219,268); y=rr.uniform(652,675)
 body+=path(f'M{x:.1f} {y:.1f} l{rr.uniform(1,8):.1f} {rr.uniform(-2,3):.1f}',s='#645644',w=.8,o=.34)
svg('Cordel y piedras · capa móvil',body,texture=1.3)
main='M341 674 Q373 650 409 632 Q432 619 443 622 Q476 620 505 644 Q538 676 530 705 Q515 739 464 760 Q412 775 377 756 Q343 741 333 713 Q326 692 341 674 Z'
defs='''<linearGradient id="wood" x1="0%" y1="19%" x2="94%" y2="88%"><stop stop-color="#b2936d"/><stop offset=".37" stop-color="#c1a17a"/><stop offset=".74" stop-color="#7d6044"/><stop offset="1" stop-color="#4e3a2c"/></linearGradient><clipPath id="b"><path d="'''+main+'''"/></clipPath>'''
body=path(main,'url(#wood)','#453529',2.45)
body+=path('M337 705 Q352 749 411 751 Q466 753 521 704 Q525 727 489 748 Q448 770 408 766 Q346 758 337 718Z','#524234','#604735',.9,.61)
body+='<g clip-path="url(#b)">'
for j in range(38):
 x0=315+rr.uniform(-4,25); y0=650+j*3.1
 body+=path(f'M{x0:.1f} {y0:.1f} C395 {y0-40:.1f} 450 {y0+36:.1f} 540 {y0-4:.1f}',s=rr.choice(['#523c2a','#664330','#e3b787']),w=rr.uniform(.45,1.45),o=rr.uniform(.10,.51))
body+='</g>'
body+=path('M390 651 Q389 638 403 627 Q419 617 436 620 Q449 617 460 623 L472 636 Q451 654 420 657 Q404 657 390 651Z','#927454','#4f3f2f',1.7,.98)
body+=path('M399 638 Q410 623 440 624 Q453 626 460 631 Q449 643 428 647 Q410 649 400 644Z','#baa07e','#68513b',1.05,.94)
body+=path('M388 644 C402 652 427 653 456 640 Q467 633 462 626 M475 728 Q447 746 413 748 Q386 746 372 739',s='#e8cc9b',w=1.25,o=.60)
body+=path('M349 718 Q373 759 415 763 M459 756 Q488 745 504 732 M423 625 L436 623',s='#3d3027',w=1.4,o=.75)
svg('Cuenco de madera volcado · capa móvil',body,defs,texture=1.5)
defs='<linearGradient id="s" x1="0%" y1="10%" x2="80%" y2="100%"><stop stop-color="#c5a17e"/><stop offset="1" stop-color="#8f6e54"/></linearGradient>'
body=path('M694 417 Q678 519 655 598 Q658 656 624 720 Q594 772 549 798 Q530 804 520 788 Q515 776 526 750 Q534 731 564 715 Q594 696 608 653 Q606 616 582 568 Q563 515 570 459Z','url(#s)','#5a4637',2.0,.95)
body+=path('M564 715 Q589 713 625 689 Q619 725 592 749 Q560 783 534 791 Q525 791 520 785 Q532 753 564 715Z','#978467','#514537',2,.95)
body+=path('M522 792 Q540 793 569 769 Q624 736 636 699 Q625 754 590 781 Q548 815 528 806Z','#5d4d3b','#554633',1.7,.91)
body+=path('M539 744 Q564 734 592 733 L611 722 L617 715 Q595 711 572 720 L550 730Z','#634b35','#514033',1.8,.99)
body+=path('M572 719 Q602 704 616 673 L631 673 Q616 700 611 723Z','#776047','#57412f',1.7,.95)
body+=path('M609 610 Q635 604 657 608 L655 624 Q634 617 612 628Z','#785d42','#594635',2,.86)
body+=path('M565 454 Q569 537 592 579 Q649 588 674 564 L706 461 L720 323 Q640 361 563 349Z','#a89b81','#766a54',1.25,.84)
for d in ['M573 381 Q589 460 597 510','M610 371 Q602 495 624 565','M651 372 Q660 488 644 564','M683 378 Q680 468 663 534','M584 559 Q638 579 676 551','M530 774 Q552 772 572 750','M546 759 Q554 757 559 751','M569 745 Q573 747 581 741']:
 body+=path(d,s='#5b5040',w=1.3,o=.66)
svg('Sandalia y borde de túnica · Elian',body,defs,texture=1.2)
render=layers[0][1].copy()
for _,im in layers[1:]:render=Image.alpha_composite(render,im)
stack=ET.Element('image',w=str(W),h=str(H),name='El cuenco volcado · C08',version='0.0.3'); st=ET.SubElement(stack,'stack')
with zipfile.ZipFile('C08_KRITA_CUENCO.ora','w') as z:
 z.writestr('mimetype','image/openraster',compress_type=zipfile.ZIP_STORED)
 for j,(name,im) in list(enumerate(layers))[::-1]:
  src=f'data/layer{j}.png'
  ET.SubElement(st,'layer',name=name,src=src,x='0',y='0',opacity='1.0',visibility='visible',attrib={'composite-op':'svg:src-over'})
  b=io.BytesIO();im.save(b,'PNG');z.writestr(src,b.getvalue())
 z.writestr('stack.xml',ET.tostring(stack,encoding='utf-8'))
 b=io.BytesIO();render.save(b,'PNG');z.writestr('mergedimage.png',b.getvalue())
render.convert('RGB').save('boceto_local.jpg',quality=91)
