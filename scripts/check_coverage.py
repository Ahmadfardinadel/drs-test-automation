import sys, xml.etree.ElementTree as ET

def main(path='coverage.xml', min_total=70.0):
    tree = ET.parse(path)
    root = tree.getroot()
    rate = float(root.attrib.get('line-rate', 0.0)) * 100.0
    print(f'Total coverage: {rate:.2f}% (required >= {min_total:.2f}%)')
    if rate + 1e-9 < min_total:
        print('Coverage threshold not met.', file=sys.stderr)
        sys.exit(2)

if __name__ == '__main__':
    min_req = float(sys.argv[1]) if len(sys.argv) > 1 else 70.0
    main(min_total=min_req)
