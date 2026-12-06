# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

INK=RGBColor(0x1B,0x2A,0x41); BRICK=RGBColor(0xB8,0x53,0x2E)
doc=Document()
sec=doc.sections[0]
sec.page_width=Cm(21); sec.page_height=Cm(29.7)
sec.top_margin=Cm(2.3); sec.bottom_margin=Cm(2.2)
sec.left_margin=Cm(2.5); sec.right_margin=Cm(2.5)

def rtl(p):
    pPr=p._p.get_or_add_pPr()
    b=OxmlElement('w:bidi'); pPr.append(b)
    return p

def para(text='', size=14, bold=False, align='right', indent=0, color=None, space_after=6, italic=False):
    p=doc.add_paragraph(); rtl(p)
    p.paragraph_format.space_after=Pt(space_after)
    p.paragraph_format.space_before=Pt(0)
    p.paragraph_format.line_spacing=1.5
    if align=='center': p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    elif align=='justify': p.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
    else: p.alignment=WD_ALIGN_PARAGRAPH.RIGHT
    if indent: p.paragraph_format.first_line_indent=Cm(indent)
    r=p.add_run(text)
    r.font.size=Pt(size); r.font.bold=bold; r.font.italic=italic
    r.font.name='Arial'
    r._element.rPr.rFonts.set(qn('w:cs'),'Arial')
    rPr=r._element.get_or_add_rPr(); e=OxmlElement('w:rtl'); rPr.append(e)
    if color is not None: r.font.color.rgb=color
    return p

def page_break():
    doc.add_page_break()

# ---------- cover ----------
para('')
para('')
para('[عنوان البحث]', 20, True, 'center', 0, INK, 10)
para('[اسم المدرسة أو الجهة]', 14, False, 'center', 0, INK, 26)
para('إعداد', 14, True, 'center', 0, INK, 6)
para('[اسم الباحث بالكامل]', 16, True, 'center', 0, BRICK, 6)
para('[الطالب بالفرقة ... – تخصص ...]', 13, False, 'center', 0, INK, 22)
para('تحت إشراف', 14, True, 'center', 0, INK, 6)
para('[د/ اسم المشرف]', 15, True, 'center', 0, BRICK, 22)
para('[كلية ... — جامعة ...]', 14, False, 'center', 0, INK, 8)
para('[العام الدراسي ٢٠٢٦ / ٢٠٢٧]', 13, False, 'center', 0, INK, 0)
page_break()

# ---------- شكر وتقدير ----------
para('شكر وتقدير', 16, True, 'right', 0, INK, 14)
para('أتقدم بخالص الشكر والتقدير إلى [من تحب أن تشكرهم: مديرة المدرسة / المعلمين / المشرف]، على ما قدموه من تعاون ودعم.', 14, False, 'justify', 1)
page_break()

# ---------- فهرس ----------
para('فهرس المحتويات', 16, True, 'right', 0, INK, 12)
items=[('المقدمة',''),('أولا: الإحساس بالمشكلة',''),('ثانيا: أسئلة البحث',''),('ثالثا: أهداف البحث',''),
       ('رابعا: أهمية البحث',''),('خامسا: مصطلحات البحث',''),('سادسا: الإطار النظري والدراسات السابقة',''),
       ('سابعا: منهج الدراسة وأدواتها',''),('ثامنا: أداة الدراسة',''),('تاسعا: التحليل والنتائج',''),
       ('عاشرا: مناقشة النتائج والمقترحات',''),('المراجع','')]
t=doc.add_table(rows=1, cols=2); t.style='Table Grid'
hdr=t.rows[0].cells
for i,txt in enumerate(['الموضوع','الصفحة']):
    p=hdr[i].paragraphs[0]; rtl(p); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    r=p.add_run(txt); r.font.bold=True; r.font.size=Pt(13); r.font.name='Arial'
    rPr=r._element.get_or_add_rPr(); rPr.append(OxmlElement('w:rtl'))
for name,_ in items:
    cells=t.add_row().cells
    p=cells[0].paragraphs[0]; rtl(p); p.alignment=WD_ALIGN_PARAGRAPH.RIGHT
    r=p.add_run(name); r.font.size=Pt(12.5); r.font.name='Arial'
    rPr=r._element.get_or_add_rPr(); rPr.append(OxmlElement('w:rtl'))
    p2=cells[1].paragraphs[0]; rtl(p2); p2.alignment=WD_ALIGN_PARAGRAPH.CENTER
    r2=p2.add_run(''); r2.font.size=Pt(12.5)
para('')
para('اكتب أرقام الصفحات في العمود الشمال بعد ما تخلص البحث، عشان الفهرس يطابق الصفحات فعلا.', 11.5, False, 'right', 0, BRICK, 0, italic=True)
page_break()

SECTIONS=[
 ('المقدمة',['اكتب هنا مقدمة البحث: تمهيد عام عن الموضوع، وأهميته، ثم جملة توصل للبحث الحالي.']),
 ('أولا: الإحساس بالمشكلة',['اشرح من أين جاء إحساسك بالمشكلة: ملاحظات ميدانية، أدلة وثائقية (سجلات، درجات)، أحاديث مهنية، دراسات سابقة.']),
 ('ثانيا: أسئلة البحث',['١. ما واقع ...؟','٢. ما أسباب ...؟','٣. ما المقترحات ...؟']),
 ('ثالثا: أهداف البحث',['يهدف البحث إلى:','١. ...','٢. ...']),
 ('رابعا: أهمية البحث',['الأهمية النظرية: ...','الأهمية التطبيقية: ...']),
 ('خامسا: مصطلحات البحث',['المصطلح الأول: التعريف الإجرائي ...','المصطلح الثاني: ...']),
 ('سادسا: الإطار النظري والدراسات السابقة',['المحور الأول: ...','المحور الثاني: ...','الدراسات السابقة: دراسة (اسم، سنة) هدفت إلى ... وتوصلت إلى ...','التعقيب على الدراسات السابقة: ...']),
 ('سابعا: منهج الدراسة وأدواتها وعينتها',['منهج الدراسة: المنهج الوصفي التحليلي.','أداة الدراسة: استبانة من ( ) عبارات.','عينة الدراسة: ...','طرق تحليل البيانات: التكرارات والنسب المئوية والمتوسطات.']),
 ('ثامنا: أداة الدراسة',['عبارات الاستبانة موزعة على المحاور، مع مقياس ثلاثي (موافق / موافق إلى حد ما / غير موافق).']),
 ('تاسعا: التحليل والنتائج',['اعرض الجداول: العبارة، التكرارات، النسبة المئوية، المتوسط، الترتيب. ثم اكتب قراءة وصفية لكل محور.']),
 ('عاشرا: مناقشة النتائج والمقترحات',['ناقش النتائج واربطها بالدراسات السابقة، واكتب المقترحات والتوصيات.']),
]
for name,lines in SECTIONS:
    para(name, 16, True, 'right', 0, INK, 10)
    for ln in lines:
        para(ln, 14, False, 'justify', 1)

para('المراجع', 16, True, 'right', 0, INK, 10)
para('أولا: المراجع العربية', 14, True, 'right', 0, INK, 6)
para('• اسم العائلة، الاسم الأول (سنة). عنوان الدراسة. اسم المجلة أو الجهة، المجلد(العدد)، الصفحات.', 13, False, 'justify', 0)
para('• مثال: محمد، هدى أحمد يسري (2017). أثر استخدام القصص الرقمية التفاعلية في تنمية بعض مهارات الفهم المسموع. رسالة ماجستير غير منشورة، كلية التربية، جامعة عين شمس.', 12.5, False, 'justify', 0)
para('ثانيا: المراجع الأجنبية', 14, True, 'right', 0, INK, 6)
para('• Surname, A. (Year). Title of the study. Journal Name, Volume(Issue), pages. https://doi.org/...', 13, False, 'left', 0)
para('')
para('ملاحظة: اكتب المراجع بترتيب أبجدي، والتزم بنفس الصيغة في كل مرجع.', 11.5, False, 'right', 0, BRICK, 0, italic=True)

doc.save('research-template.docx')
print('saved research-template.docx')
