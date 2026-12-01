from colour import FLOAT_ERROR, HEX, RGB, Color, hex2web, web2hex


def test_teal_color_name():
    c = Color("teal")
    assert c.web == "teal"
    assert c.hex_l == "#008080"
    assert Color("#008080").web == "teal"
    assert web2hex("teal", force_long=True) == "#008080"
    assert hex2web("#008080") == "teal"
    assert HEX.TEAL == "#008080"
    expected_rgb = (0.0, 128.0 / 255, 128.0 / 255)
    assert all(
        abs(a - b) < FLOAT_ERROR for a, b in zip(RGB.TEAL, expected_rgb)
    )
