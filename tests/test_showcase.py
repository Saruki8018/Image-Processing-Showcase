import random

from PIL import Image, ImageDraw

from showcase.classify import _UnionFind
from showcase.demo import compare


def picture(seed: int) -> Image.Image:
    rng = random.Random(seed)
    image = Image.new("RGB", (320, 240), "white")
    draw = ImageDraw.Draw(image)
    for _ in range(25):
        x, y = rng.randrange(280), rng.randrange(200)
        color = tuple(rng.randrange(256) for _ in range(3))
        draw.rectangle((x, y, x + rng.randrange(20, 90), y + rng.randrange(20, 90)), fill=color)
    return image


def test_resized_copy_matches(tmp_path):
    original = picture(1)
    original.save(tmp_path / "a.png")
    original.resize((160, 120)).save(tmp_path / "b.jpg", quality=85)
    assert compare(tmp_path / "a.png", tmp_path / "b.jpg") is not None


def test_different_pictures_do_not_match(tmp_path):
    picture(1).save(tmp_path / "a.png")
    picture(2).save(tmp_path / "b.png")
    assert compare(tmp_path / "a.png", tmp_path / "b.png") is None


def test_grouping_is_transitive():
    groups = _UnionFind()
    groups.union("a", "b")
    groups.union("b", "c")
    assert groups.find("c") == groups.find("a")
