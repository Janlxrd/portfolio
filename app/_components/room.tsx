"use client";

import { useEffect, useRef, useState } from "react";
import type { CSSProperties } from "react";

import type { RoomItem } from "../_lib/content";
import { PixelText } from "./pixel-text";

export function Room({ items }: { items: RoomItem[] }) {
  const [selectedId, setSelectedId] = useState(items[0].id);
  const [copyLabel, setCopyLabel] = useState<string | null>(null);
  const scrollRef = useRef<HTMLDivElement>(null);
  const selected = items.find((item) => item.id === selectedId) ?? items[0];

  useEffect(() => {
    const scroller = scrollRef.current;
    if (scroller) scroller.scrollLeft = (scroller.scrollWidth - scroller.clientWidth) / 2;
  }, []);

  useEffect(() => {
    if (!copyLabel) return;
    const timeout = window.setTimeout(() => setCopyLabel(null), 1800);
    return () => window.clearTimeout(timeout);
  }, [copyLabel]);

  async function copy(text: string) {
    try {
      await navigator.clipboard.writeText(text);
      setCopyLabel("copied");
    } catch {
      setCopyLabel("can't copy");
    }
  }

  return (
    <>
      <div className="room-scroll" ref={scrollRef}>
        <div className="room">
          <div className="room-cat" aria-hidden="true" />
          {items.map((item) => {
            const [x, y, width, height] = item.box;

            return (
              <button
                aria-pressed={item.id === selected.id}
                className="room-item"
                key={item.id}
                onClick={() => {
                  setSelectedId(item.id);
                  setCopyLabel(null);
                }}
                style={{ "--x": x, "--y": y, "--w": width, "--h": height } as CSSProperties}
                type="button"
              >
                <span className="room-label">
                  <PixelText text={item.label} />
                  <span className="sr-only">{item.label}</span>
                </span>
              </button>
            );
          })}
        </div>
      </div>

      <section aria-label="Selected object" aria-live="polite" className="textbox">
        <div className="textbox-copy">
          <h2>{selected.title}</h2>
          <p>{selected.text}</p>
        </div>
        <div className="textbox-actions">
          {selected.actions.map((action) =>
            "copy" in action ? (
              <button key={action.label} onClick={() => copy(action.copy)} type="button">
                {copyLabel ?? action.label}
              </button>
            ) : (
              <a href={action.href} key={action.label}>
                {action.label}
              </a>
            )
          )}
        </div>
      </section>
    </>
  );
}
