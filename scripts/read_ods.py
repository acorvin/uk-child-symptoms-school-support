"""Read an ODS workbook into {sheet: rows}, using the standard library only."""
import xml.etree.ElementTree as ET
import zipfile

T = "{urn:oasis:names:tc:opendocument:xmlns:table:1.0}"
O = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"


def sheets(path):
    root = ET.fromstring(zipfile.ZipFile(path).read("content.xml"))
    out = {}
    for table in root.iter(T + "table"):
        rows = []
        for row in table.iter(T + "table-row"):
            cells = []
            for cell in row:
                value = cell.get(O + "value")
                text = " ".join("".join(cell.itertext()).split())
                n = min(int(cell.get(T + "number-columns-repeated", "1")), 30)
                cells += [float(value) if value is not None else text] * n
            while cells and cells[-1] == "":
                cells.pop()
            if cells:
                rows.append(cells)
        out[table.get(T + "name")] = rows
    return out
