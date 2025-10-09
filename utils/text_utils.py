def to_surrogate_pair(unicode_str):
    """Convert characters to surrogate pairs for emoji-safe WhatsApp automation"""
    result = []
    for char in unicode_str:
        if ord(char) > 0xFFFF:
            char = ord(char) - 0x10000
            result.append(chr((char >> 10) + 0xD800))
            result.append(chr((char & 0x3FF) + 0xDC00))
        else:
            result.append(char)
    return ''.join(result)
