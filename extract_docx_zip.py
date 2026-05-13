import zipfile
import xml.etree.ElementTree as ET

def extract_text_from_docx(path):
    ns_w = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
    
    with zipfile.ZipFile(path) as docx:
        xml_content = docx.read('word/document.xml')
        
    tree = ET.fromstring(xml_content)
    
    out = []
    for p in tree.iter(f'{ns_w}p'):
        para_text = []
        for r in p.iter(f'{ns_w}r'):
            # Check for highlight
            highlight = False
            rPr = r.find(f'{ns_w}rPr')
            if rPr is not None:
                highlight_node = rPr.find(f'{ns_w}highlight')
                if highlight_node is not None and highlight_node.get(f'{ns_w}val') != 'none':
                    highlight = True
                    
            # Get text
            t_node = r.find(f'{ns_w}t')
            if t_node is not None and t_node.text:
                text = t_node.text
                if highlight:
                    text = f'[[HIGHLIGHTED: {text}]]'
                para_text.append(text)
        
        if para_text:
            out.append(''.join(para_text))
            
    with open('baocao_extracted.txt', 'w', encoding='utf-8') as f:
        f.write('\n'.join(out))
    print("Extracted successfully using zipfile")

extract_text_from_docx(r'C:\Users\Hieu\Downloads\WEB b2\baocao\Báo cáo dự án lập trình web WIL (1).docx')
