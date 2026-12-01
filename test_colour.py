from colour import Color, rgb2hsl


def test_lime_rgb_precision():
    assert Color("lime").rgb == (0.0, 1.0, 0.0)
    assert Color("#00FF00").rgb == (0.0, 1.0, 0.0)
    assert Color(rgb=(0, 1, 0)).rgb == (0.0, 1.0, 0.0)


def test_rgb2hsl_exact_green_hue():
    assert rgb2hsl((0.0, 1.0, 0.0)) == (1.0 / 3, 1.0, 0.5)
    assert rgb2hsl((0.2, 0.8, 0.2))[0] == 1.0 / 3
