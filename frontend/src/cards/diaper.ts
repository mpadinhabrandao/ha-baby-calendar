// Diapers: wet, dirty, both, and the stool type and colour right after a dirty one.

import { html, type TemplateResult } from "lit";

import { BabyCard } from "../base";
import type { TextKey } from "../i18n";
import type { Baby } from "../types";

const CONTENTS = ["wet", "dirty", "both"] as const;
const STOOLS = ["normal", "soft", "hard", "diarrhea"] as const;
const CLOSED_KEY = "baby-calendar-stool-closed";

/** The diaper whose question was closed on this device, per baby. */
function readClosed(): Record<string, string> {
  try {
    return JSON.parse(window.localStorage.getItem(CLOSED_KEY) ?? "{}") ?? {};
  } catch {
    return {};
  }
}

function writeClosed(closed: Record<string, string>): void {
  try {
    window.localStorage.setItem(CLOSED_KEY, JSON.stringify(closed));
  } catch {
    // Without storage the question stays closed until the page reloads.
  }
}

export class DiaperCard extends BabyCard {
  protected tracker = "diaper";
  protected titleKey: TextKey = "diapers";
  protected accent = "var(--amber-color, #ffc107)";

  private _closed: Record<string, string> = readClosed();


  protected renderBody(baby: Baby): TemplateResult {
    return html`
      <div class="row">
        ${CONTENTS.map(
          (content) => html`<button
            class="big"
            @click=${() =>
              this.log(
                `diaper_${content}`,
                "log_diaper",
                { content },
                this.text(`diaper_${content}` as TextKey),
              )}
          >
            ${this.text(content)}
          </button>`,
        )}
      </div>
      ${this.renderQuestion(baby)}
    `;
  }

  private renderQuestion(baby: Baby): TemplateResult | string {
    const prompt = this.entity(baby, "stool_prompt");
    if (prompt?.state !== "on") return "";
    const diaper = this.entity(baby, "diaper_last")?.state ?? "";
    if (this._closed[baby.entry_id] === diaper) return "";
    const needsType = prompt.attributes.needs_type !== false;
    const colors = (baby.stool_colors ?? []).filter(
      (color) => baby.entities[`stool_color_${color.id}`],
    );
    const needsColor = prompt.attributes.needs_color !== false && colors.length > 0;
    if (!needsType && !needsColor) return "";
    return html`<div class="question" role="group" aria-label=${this.text("stool_question")}>
      <div class="question-head">
        <p class="ask">${this.text("stool_question")}</p>
        <button
          class="close"
          aria-label=${this.text("close")}
          title=${this.text("close")}
          @click=${() => this.close(baby, diaper)}
        >
          ×
        </button>
      </div>
      ${needsType
        ? html`<p class="label">${this.text("stool_type")}</p>
            <div class="row" style="--columns: 2">
              ${STOOLS.map(
                (stool) => html`<button
                  class="big"
                  @click=${() => this.press(`stool_${stool}`, baby.entities[`stool_${stool}`])}
                >
                  ${this.text(`stool_${stool}` as TextKey)}
                </button>`,
              )}
            </div>`
        : ""}
      ${needsColor
        ? html`<p class="label">${this.text("stool_color")}</p>
            <div class="colors">
              ${colors.map(
                (color) => html`<button
                  class="color"
                  @click=${() =>
                    this.press(`stool_color_${color.id}`, baby.entities[`stool_color_${color.id}`])}
                >
                  <span class="swatch" style="background: ${color.swatch}"></span>${color.name}
                </button>`,
              )}
            </div>`
        : ""}
      <p class="hint">${this.text("stool_optional")}</p>
    </div>`;
  }

  private press(key: string, entityId: string | undefined): void {
    if (!entityId) return;
    this.act(key, () => this.call("button", "press", { entity_id: entityId }));
  }

  private close(baby: Baby, diaper: string): void {
    this._closed = { ...readClosed(), [baby.entry_id]: diaper };
    writeClosed(this._closed);
    this.requestUpdate();
  }
}
