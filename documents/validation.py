"""Restrict stored Quill Deltas to the formatting this product supports."""
MAX_TEXT_LENGTH = 1_048_576
MAX_FILE_SIZE = 1_048_576


def validate_content(value):
    if not isinstance(value, dict) or set(value) != {'ops'} or not isinstance(value['ops'], list):
        raise ValueError('Invalid document format.')
    ops = value['ops']
    if not ops or len(ops) > 100_000:
        raise ValueError('Invalid or excessively complex document.')
    size = 0
    for op in ops:
        if not isinstance(op, dict) or set(op) - {'insert', 'attributes'} or not isinstance(op.get('insert'), str) or not op['insert']:
            raise ValueError('Only text and supported formatting are allowed.')
        if '\x00' in op['insert'] or any(0xD800 <= ord(c) <= 0xDFFF for c in op['insert']):
            raise ValueError('Invalid text characters.')
        size += len(op['insert'])
        if size > MAX_TEXT_LENGTH:
            raise ValueError('Document is too long.')
        attrs = op.get('attributes', {})
        if not isinstance(attrs, dict):
            raise ValueError('Invalid formatting.')
        for key, val in attrs.items():
            valid = ((key in ('bold', 'italic', 'underline') and val is True)
                     or (key == 'header' and type(val) is int and val in (1, 2, 3))
                     or (key == 'list' and val in ('ordered', 'bullet')))
            if not valid:
                raise ValueError('Unsupported formatting.')
    if not ops[-1]['insert'].endswith('\n'):
        raise ValueError('Document must end in a newline.')
    return value


def validate_title(value):
    if not isinstance(value, str) or not value.strip() or len(value.strip()) > 160:
        raise ValueError('Enter a title between 1 and 160 characters.')
    if '\x00' in value or any(0xD800 <= ord(c) <= 0xDFFF for c in value):
        raise ValueError('Invalid title characters.')
    return value.strip()
