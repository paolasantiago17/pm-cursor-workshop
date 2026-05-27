/**
 * WKT-102: Update settings copy — small, low-risk change.
 */
import React from "react";

const COPY = {
  title: "Workspace settings",
  subtitle: "Manage billing, members, and integrations.",
  saveLabel: "Save changes",
};

export function SettingsCopy() {
  return (
    <section className="settings-copy" data-ticket="WKT-102">
      <h1>{COPY.title}</h1>
      <p>{COPY.subtitle}</p>
      <button type="button">{COPY.saveLabel}</button>
    </section>
  );
}

export default SettingsCopy;
