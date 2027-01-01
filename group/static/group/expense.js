// Shows each person's share while you fill in the bill.
// This is only a preview: the server calculates the real shares.
const amount = document.querySelector("#id_amount");
const people = document.querySelectorAll(".people input[type=checkbox]");
const preview = document.querySelector("#share-preview");
const everyone = document.querySelector("#everyone");

function updatePreview() {
    const count = [...people].filter((box) => box.checked).length;
    const total = Number(amount.value);

    if (count === 0) {
        preview.textContent = "Choose who shares this bill.";
    } else if (total > 0) {
        const share = (total / count).toLocaleString("en-IN", {
            minimumFractionDigits: 2,
            maximumFractionDigits: 2,
        });
        preview.textContent = count === 1 ? `1 person: ₹${share}` : `${count} people, about ₹${share} each`;
    } else {
        preview.textContent = count === 1 ? "1 person" : `${count} people`;
    }
}

everyone.hidden = false;
everyone.addEventListener("click", () => {
    people.forEach((box) => { box.checked = true; });
    updatePreview();
});
amount.addEventListener("input", updatePreview);
people.forEach((box) => box.addEventListener("change", updatePreview));
updatePreview();
