import xml.etree.ElementTree as ET
import xml.parsers.expat as expat

from .load import InputError


def escape(value: str) -> str:
    return value[:40].encode("unicode_escape").decode("ascii") + ("..." if len(value) > 40 else "")


def local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def reject_declarations(data: bytes) -> None:
    # Let Expat identify real declarations in the document's encoding.
    parser = expat.ParserCreate()
    def reject(*_args: object) -> None:
        raise InputError("DOCTYPE is not allowed")
    parser.StartDoctypeDeclHandler = reject
    parser.EntityDeclHandler = reject
    try:
        parser.Parse(data, True)
    except (expat.ExpatError, ValueError, LookupError):
        # Standalone entity declarations are malformed XML. Preserve the
        # existing input-error category without parsing them a second time.
        if b"<!ENTITY" in data.replace(b"\x00", b""):
            raise InputError("DOCTYPE is not allowed")
        raise InputError("not valid XML")


def parse_pain(data: bytes) -> ET.Element:
    if not data:
        raise InputError("input is empty")
    if len(data) > 1048576:
        raise InputError("input is too large")
    reject_declarations(data)
    try:
        root = ET.fromstring(data)
        init = None
        for element in root.iter():
            if local_name(element.tag) == "CstmrCdtTrfInitn":
                if init is not None:
                    raise InputError("multiple CstmrCdtTrfInitn elements")
                init = element
        if init is not None:
            inside = {id(element) for element in init.iter()}
            if any(local_name(element.tag) in ("PmtInf", "CdtTrfTxInf") and id(element) not in inside for element in root.iter()):
                raise InputError("payment elements outside CstmrCdtTrfInitn")
            return init
    except (ET.ParseError, ValueError, RecursionError, LookupError):
        raise InputError("not valid XML")
    raise InputError("not a pain.001 file")
