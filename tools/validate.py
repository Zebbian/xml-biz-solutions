import sys
from lxml import etree
for path in sys.argv[1:]:
    try:
        etree.parse(path, etree.XMLParser(dtd_validation=True, load_dtd=True, no_network=True))
        print(f"PASS  {path}  -> well-formed and valid against DTD")
    except etree.XMLSyntaxError as e:
        print(f"FAIL  {path}\n      {e}")
