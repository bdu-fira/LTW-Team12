import zipfile
import xml.etree.ElementTree as ET

def extract_text_from_docx(path, out_path):
    ns_w = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
    with zipfile.ZipFile(path) as docx:
        xml_content = docx.read('word/document.xml')
    tree = ET.fromstring(xml_content)
    out = []
    for p in tree.iter(f'{ns_w}p'):
        para_text = []
        for r in p.iter(f'{ns_w}r'):
            t_node = r.find(f'{ns_w}t')
            if t_node is not None and t_node.text:
                para_text.append(t_node.text)
        if para_text:
            out.append(''.join(para_text))
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(out))
    print(f"Extracted to {out_path}")

extract_text_from_docx(
    r'C:\Users\Hieu\Downloads\WEB b2\baocao\Mau-bao-cao-du-an-lap-trinh-web-WIL.docx',
    r'C:\Users\Hieu\Downloads\WEB b2\mau_extracted.txt'
)
