from docx import Document
from docx.shared import Pt,Mm,RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import re
d=Document();s=d.sections[0];s.page_height=Mm(297);s.page_width=Mm(210);s.left_margin=s.right_margin=Mm(22);s.top_margin=Mm(22);s.bottom_margin=Mm(21)
g='11635D';n='172E42'
def font(r,size,b=False,c=n,f='Liberation Sans'):
 r.font.name=f;r.font.size=Pt(size);r.bold=b;r.font.color.rgb=RGBColor.from_string(c)
def txt(t):return re.sub(r' (?=[%?!]|[0-9]{3}\b)',' ',t)
font(s.header.paragraphs[0].add_run('FONDATION ROBERT DE SORBON      /      FISCALITÉ                                      VERSION DÉFINITIVE'),8,True,g)
p=s.footer.paragraphs[0];font(p.add_run('DÉCEMBRE 2026      /      LES PROPOSITIONS                                                                     SORBON     •     '),8,True,g)
x=OxmlElement('w:fldSimple');x.set(qn('w:instr'),'PAGE');p._p.append(x)
FIG={'marginal':('Graphique 1. Taux prélevé sur un euro de plus','Salarié seul sans enfant ; impôt sur le revenu, CSG, CRDS et contribution sur les hauts revenus, en % d’un euro de revenu supplémentaire après cotisations sociales. Lissage seul : même forme que le barème retenu (8 % au premier euro, 50 % en haut), niches et quotients conservés, recette inchangée (la valeur des niches est supposée ne pas dépendre du barème). Réforme retenue : la plupart des niches supprimées, même recette. Droit 2025. Calculs des auteurs.'),
 'moyen':('Graphique 2. Part du revenu payée en impôt','Même champ et mêmes barèmes que le graphique 1 : impôt sur le revenu, CSG, CRDS et contribution sur les hauts revenus, divisés par le revenu après cotisations sociales. Calculs des auteurs.')}
for j,page in enumerate(open('note.txt').read().strip().split('\n@\n')):
 for i,t in enumerate(page.splitlines()):
  if t=='TABLE':
   tab=d.add_table(rows=0,cols=4)
   for k,line in enumerate(['Transition foncière|2029|2032|2040','Trois ans|+1,1|+11,5|+13,8','Dix ans|−2,3|+8,5|+13,7','Vingt ans|−3,1|+6,8|+11,4']):
    for l,(cell,v) in enumerate(zip(tab.add_row().cells,line.split('|'))):
     sh=OxmlElement('w:shd');sh.set(qn('w:fill'),g if not k else ['E3F0ED','F3F7F6'][k%2]);cell._tc.get_or_add_tcPr().append(sh);p=cell.paragraphs[0];p.alignment=2 if l else 0;p.paragraph_format.space_before=p.paragraph_format.space_after=Pt(4);font(p.add_run(v),9,not k,'FFFFFF' if not k else n)
   font(d.add_paragraph().add_run('Solde annuel des quatre réformes, toutes administrations publiques, en milliards d’euros de 2025. Calculs des auteurs.'),8,False,g);continue
  if t.startswith('FIGURE '):
   k=t.split()[1];ti,no=FIG[k]
   q=d.add_paragraph();q.paragraph_format.space_after=Pt(2);q.paragraph_format.keep_with_next=True;font(q.add_run(ti),10,True,n)
   q=d.add_paragraph();q.paragraph_format.space_after=Pt(0);q.paragraph_format.keep_with_next=True;q.add_run().add_picture(f'fig_taux_{k}.png',width=Mm(166))
   q=d.add_paragraph();q.paragraph_format.space_after=Pt(10);font(q.add_run(no),8,False,g);continue
  p=d.add_paragraph();a=p.paragraph_format;a.space_after=Pt(8);a.line_spacing=Pt(15.4)
  if i==0 or t.startswith('#'):
   p.style='Heading 1' if not i else 'Heading 2';a.page_break_before=bool(j and not i);a.space_before=Pt(0 if not i else 5);a.line_spacing=Pt(29 if not i else 19);font(p.add_run(t.lstrip('#')),20 if not i else 14,True,n if not i else g)
  else:
   for z,u in enumerate(txt(t).split('*')):font(p.add_run(u),12.2,z==1,n,'Liberation Serif')
 if j in (1,2,3):
  refs={1:'Sur le principe suédois dit « hälften kvar », voir Ekonomifakta, « Kan staten gå back på en skatt ? », et SOU 2002:47, Våra skatter ? Les calculs sont détaillés dans la fiche de chiffrage sur l’impôt sur le revenu et dans l’annexe A-Z.',2:'Bérard et Trannoy (2018), Économie et Statistique, n° 500-502, estiment une baisse nette des transactions de 6 % sur les trois premiers mois, sans effet durable établi. Sur logement et fécondité, voir OCDE, Panorama de la société 2024, chap. 1.',3:'Calculs des auteurs. La prime représenterait 0,75 à 1,5 milliard d’euros de redéploiement annuel pour 150 000 à 300 000 logements nets. Son effet sur la construction reste à établir.'}
  font(d.add_paragraph().add_run(refs[j]),8.5,False,g)
d.save('Propositions-Sorbon-vdef.docx')
