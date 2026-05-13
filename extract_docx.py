import sys
import subprocess
try:
    import docx
except ImportError:
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'python-docx'])
    import docx

def main():
    doc = docx.Document(r'C:\Users\Hieu\Downloads\WEB b2\baocao\Báo cáo dự án lập trình web WIL (1).docx')
    out = []
    for para in doc.paragraphs:
        runs_text = []
        for run in para.runs:
            text = run.text.replace('\n', ' ')
            if run.font.highlight_color:
                text = f'[[HIGHLIGHTED: {text}]]'
            runs_text.append(text)
        out.append(''.join(runs_text))
    
    with open(r'C:\Users\Hieu\Downloads\WEB b2\baocao_extracted.txt', 'w', encoding='utf-8') as f:
        f.write('\n'.join(out))
    print('Extracted successfully')

if __name__ == '__main__':
    main()
