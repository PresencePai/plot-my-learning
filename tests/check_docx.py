"""Check that exported Word files are valid .docx packages with readable XML."""
import sys, zipfile, xml.dom.minidom
for f in sys.argv[1:]:
    z = zipfile.ZipFile(f)
    assert z.testzip() is None
    names = set(z.namelist())
    assert {'[Content_Types].xml', '_rels/.rels', 'word/document.xml'} <= names, names
    doc = xml.dom.minidom.parseString(z.read('word/document.xml'))
    text = ' '.join(t.firstChild.data for t in doc.getElementsByTagName('w:t') if t.firstChild)
    assert 'Learning path' in text and 'ACARA' in text, text[:200]
    print('check_docx.py ok:', f, len(text), 'characters')
