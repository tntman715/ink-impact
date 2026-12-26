# Ink Impact

[Tank Battle](https://github.com/tntman715/tank-battle/tree/5383ee4)의 인쇄물 같은 색감과 박자를 웹과 영상에 적용하는 디자인 키트입니다. 원본 게임과 독립적으로 사용할 수 있습니다.

![주황색 폭발과 검은 방사선 위의 IMPACT 타이틀](assets/poster.png)

[전체 ZIP 받기](https://github.com/tntman715/ink-impact/archive/refs/heads/main.zip) · [무음 MP4](assets/impact.mp4) · [CSS](ink.css)

압축을 풀고 브라우저에서 index.html을 열면 버튼 색을 바꾸고 모션을 재생하거나 멈출 수 있습니다. 색상 선택은 웹 버튼에만 적용됩니다.

## 웹에서 사용하기

ink.css와 assets 폴더를 HTML 옆에 복사합니다. 빌드나 자바스크립트가 필요 없습니다.

```html
<link rel="stylesheet" href="ink.css">
<article class="ii-panel ii-pop">
  <span class="ii-tag">NEW</span>
  <h2>이번 주의 작업</h2>
  <img class="ii-beat" src="assets/spark.svg" width="64" alt="">
  <a class="ii-button" href="/work">작업 보기 →</a>
</article>
```

- 종이 바탕에는 `var(--ii-paper)`, 본문에는 `var(--ii-ink)`를 씁니다. 강조색은 필요한 영역에만 `--ii-signal: #a9c5ff`처럼 덮어씁니다.
- `ii-pop`은 등장할 때 한 번 튕기고, `ii-beat`는 112 BPM으로 맥동합니다. `ii-boil`은 초당 약 7번 위치를 바꿉니다. 모션 줄이기를 설정하면 자동 애니메이션을 생략합니다.
- [폭발](assets/burst.svg) · [씰](assets/seal.svg) · [별](assets/spark.svg)은 투명 배경 벡터입니다. SVG의 fill과 stroke로 색을 바꿀 수 있습니다.

## 영상에서 사용하기

assets/impact.mp4는 1920×1080, 28 fps, 120프레임짜리 무음 루프입니다. 15프레임마다 한 박자입니다. 편집기에서 클립을 이어 붙여 반복합니다. 정지 화면은 assets/poster.png입니다.

### 타이틀 다시 만들기

Python 3, Pillow, FFmpeg(libx264)가 필요합니다. macOS 기본 글꼴은 Arial Black이며 글꼴 파일은 포함하지 않습니다. 한글은 한글을 지원하는 굵은 글꼴을 지정하세요.

```sh
python3 -m pip install Pillow
FONT="/path/to/Bold.ttf" python3 render.py "새로운 시작"
```

실행하면 기존 MP4와 PNG를 덮어씁니다. 짧은 문구를 화면 폭에 맞춰 압축합니다. 색은 render.py 상단의 ink, paper, signal에서 변경합니다.
