import base64

from PIL import Image, ImageOps


def print_table(data: list, width: int, height: int):
    for pos in range(0, width * height, width):
        row = data[pos:pos+width]
        print(' '.join([f'{str(r):>3}' for r in row]))
    print('\n')


with Image.open('crop.png') as img:
    encoding = 'koi8_r'
    reduced = img.reduce((8, 8))
    alpha = reduced.getchannel('A')

    rgb = reduced.convert('RGB')
    rgb_data = rgb.get_flattened_data(0)
    print_table(rgb_data, rgb.width, rgb.height)

    rgb_dec = bytes(rgb_data)
    print_table(rgb_dec.decode(encoding), rgb.width, rgb.height)

    print(base64.b64encode(bytearray(rgb_dec)), '\n')

    inverted = ImageOps.invert(rgb)
    inverted_data = inverted.get_flattened_data(0)
    print_table(inverted_data, rgb.width, rgb.height)

    inverted_dec = bytes(inverted_data)
    print_table(inverted_dec.decode(encoding), rgb.width, rgb.height)

    print(base64.b64encode(bytearray(inverted_dec)), '\n')
