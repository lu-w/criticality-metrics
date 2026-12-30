/* Filters the rows of the property table. Each row has the names of its groups as classes. */
for (const form of document.querySelectorAll("form.property-filters")) {
  const rows = [...document.querySelectorAll("table.property-table > tbody > tr")];
  const filters = [...form.querySelectorAll("select")];

  const matches = (row, filter) =>
    !filter.value ||
    row.classList.contains(filter.value) ||
    // Metrics for any scenario are also suitable for each specific scenario type.
    (filter.name === "scenario" && filter.value !== "scenario-other" && row.classList.contains("scenario-any"));

  const update = () => {
    for (const row of rows) {
      row.hidden = !filters.every((filter) => matches(row, filter));
    }
    const shown = rows.filter((row) => !row.hidden).length;
    form.querySelector("output").textContent = `${shown} of ${rows.length} metrics`;
  };

  form.addEventListener("change", update);
  form.addEventListener("submit", (event) => event.preventDefault());
  // The browser clears the filters only after this event.
  form.addEventListener("reset", () => setTimeout(update));
  form.hidden = false;
  update();
}
