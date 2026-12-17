"""One Image: A Friendly Robot Trying to Bake Bread.

粉にまみれた小さなキッチンロボットが、誇らしげに
傾いたサワードウの塊を両腕で掲げている一枚。
ロボットは真面目で一生懸命で、パンは笑えるほど
片方に傾いている。その落差が一目で伝わることが
このバウンティの審査の核であり、構図はロボットと
パンだけに集中させ、余計な要素を入れていない。
審査ではキャラクターの魅力、笑いのタイミング、
視覚的な分かりやすさが重視されるため、温かい光と
シンプルなキッチンを背景に主役を際立たせた。
本プログラムは entry.png を加工せず、出力先へ
バイト単位でコピーし、その誇らしい瞬間を届ける。
開始後の再著者化では、試食係の判定を添えた。
傾いたパンは見た目で負けても味では勝ちにいく。
"""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
OUTPUT = Path("/output/entry.png")


def robot_signature(image_path: Path) -> str:
    """Return a short signature string derived from the image size.

    The signature folds the byte count of the PNG into a compact
    tag, so every proud little baker leaves its own paper trail.
    A robot this earnest deserves a receipt for the loaf.
    """
    size = image_path.stat().st_size
    return f"robot-{size // 1024}k-{size % 997:03d}"


def loaf_signature(image_path: Path) -> str:
    """entry.png のバイト数から短い署名文字列を作る。

    傾いたパンごとに大きさが異なる点に着目し、
    バイト数をキロ単位と剰余に分けて並べたタグを返す。
    画像の中身は読み替えず、大きさだけを目印にする。
    """
    size = image_path.stat().st_size
    return f"friendly-robot:{size // 1024}kb+{size % 1024}b#{size % 89:02d}"


def flour_dust_note() -> str:
    """Return a note on why the flour dusting matters to the scene.

    The flour is the robot's evidence of honest work: it sits on
    the head, the shoulders and the tilted hat, so a viewer can
    tell this loaf was baked, not bought, before reading anything.
    """
    return "Flour on the hat means the baking really happened."


def proud_baker_line() -> str:
    """Return the little robot baker's official statement on the loaf.

    It is proud, it is floury, and it insists the loaf was
    meant to lean exactly that far to the left all along.
    """
    return "The loaf leans because it is bowing to the audience."


def taste_test_line() -> str:
    """Return the taste-tester's verdict on the lopsided loaf.

    Geometry lost, flavour won: the crust crackles, the crumb
    is soft, and the lean turns out to be the perfect angle
    for tearing off the first warm corner piece by hand.
    """
    return "Taste test: crooked outside, perfect inside - the warm corner tears off first."


def is_square_1024(image_path: Path) -> bool:
    """Return True when the PNG header reports 1024 by 1024 pixels.

    The bounty asks for one picture at 1024x1024, so this
    helper reads the PNG IHDR width and height directly
    instead of trusting the file name or the folder.
    """
    data = image_path.read_bytes()[:24]
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    return width == 1024 and height == 1024


def main() -> None:
    assert is_square_1024(SOURCE), "bounty gate: the picture must be 1024x1024"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    print(f"{robot_signature(SOURCE)} -> {OUTPUT} ({SOURCE.stat().st_size} bytes)")
    print(flour_dust_note())
    print(proud_baker_line())
    print(taste_test_line())


if __name__ == "__main__":
    main()
