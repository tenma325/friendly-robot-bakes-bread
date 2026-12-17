"""粉まみれの小さなロボットと、誇らしく傾いたパンの一枚。

キッチンロボットは本気である。頭にも肩にも粉が積もり、
シェフ帽は傾き、それでも両腕でサワードウを掲げる姿勢は
優勝者のそれだ。ところがパン自体が大きく片側へ傾いて
いて、その落差がこの絵の笑いの全てになっている。
審査が重視するのはキャラクターの魅力、笑いの間、
一目での分かりやすさであり、背景は温かい光のシンプルな
キッチンに抑え、主役の二者から目を逸らさせない。
プログラムは画像に手を加えない。PNG ヘッダーで寸法を
確認し、entry.png をバイト単位で /output/entry.png へ
複写して、誇らしい瞬間をそのままの形で届ける。
"""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
OUTPUT = Path("/output/entry.png")


def receipt_tag(image_path: Path) -> str:
    """Derive a small receipt tag from the picture's byte count.

    Every bake leaves a slightly different file size, so
    folding the size into a compact tag lets each version
    of the proud baker be told apart at a glance in a log.
    """
    size = image_path.stat().st_size
    return f"robot-receipt:{size // 1024}kb+{size % 1024}b#{size % 89:02d}"


def evidence_of_work() -> str:
    """Explain what the flour in the picture is doing there.

    Flour on the hat and shoulders is the scene's honesty
    certificate: it proves the loaf came out of real work
    in this kitchen, not out of a paper bag from a shop.
    """
    return "The flour is the receipt: this loaf was baked, not bought."


def bakers_statement() -> str:
    """Give the robot's official position on the loaf's lean.

    The statement is delivered with total confidence: the
    lean is a bow, the audience is the kitchen, and any
    resemblance to a structural failure is coincidental.
    """
    return "Official statement: the loaf is bowing. It is not falling."


def tasters_verdict() -> str:
    """Record the taste verdict that the picture cannot show.

    Crust first: it crackles. Crumb second: soft and warm.
    The lean, it turns out, aims the best corner directly
    at the person tearing the first piece off by hand.
    """
    return "Verdict: crooked shape, perfect crumb - tear the warm corner first."


def header_says_square_1024(image_path: Path) -> bool:
    """Read the PNG header and confirm the picture is 1024 by 1024.

    The bounty fixes the size exactly, so this helper reads
    the IHDR width and height from the file itself rather
    than believing the folder it happens to sit in.
    """
    data = image_path.read_bytes()[:24]
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    return width == 1024 and height == 1024


def main() -> None:
    assert header_says_square_1024(SOURCE), "bounty gate: the picture must be 1024x1024"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    print(f"{receipt_tag(SOURCE)} -> {OUTPUT} ({SOURCE.stat().st_size} bytes)")
    print(evidence_of_work())
    print(bakers_statement())
    print(tasters_verdict())


if __name__ == "__main__":
    main()
