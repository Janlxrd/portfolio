const glyphs: Record<string, string> = {
  A: "0110/1001/1111/1001/1001",
  B: "1110/1001/1110/1001/1110",
  C: "0111/1000/1000/1000/0111",
  D: "1110/1001/1001/1001/1110",
  E: "1111/1000/1110/1000/1111",
  F: "1111/1000/1110/1000/1000",
  H: "1001/1001/1111/1001/1001",
  I: "1/1/1/1/1",
  L: "1000/1000/1000/1000/1111",
  M: "10001/11011/10101/10001/10001",
  N: "1001/1101/1011/1001/1001",
  O: "0110/1001/1001/1001/0110",
  R: "1110/1001/1110/1010/1001",
  S: "0111/1000/0110/0001/1110",
  T: "111/010/010/010/010",
  U: "1001/1001/1001/1001/0110",
  V: "10001/10001/01010/01010/00100",
  X: "101/101/010/101/101",
  " ": "00/00/00/00/00"
};

export function PixelText({ text }: { text: string }) {
  let x = 0;
  let path = "";

  for (const char of text.toUpperCase()) {
    const rows = glyphs[char].split("/");

    rows.forEach((row, y) => {
      [...row].forEach((bit, column) => {
        if (bit === "1") path += `M${x + column} ${y}h1v1h-1z`;
      });
    });

    x += rows[0].length + 1;
  }

  return (
    <svg aria-hidden="true" className="pixel-text" shapeRendering="crispEdges" viewBox={`0 0 ${x - 1} 5`}>
      <path d={path} fill="currentColor" />
    </svg>
  );
}
