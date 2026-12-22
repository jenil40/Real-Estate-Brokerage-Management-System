// Commission savings calculator
(function () {
  const root = document.getElementById("calc");
  if (!root) return;
  const $ = (id) => document.getElementById(id);
  const fmt = (n) => "₹" + Math.round(n).toLocaleString("en-IN");
  const ours = +root.dataset.fee, theirs = +root.dataset.traditional;

  function run() {
    const price = Math.max(0, +$("price").value || 0);
    const rate = Math.max(0, +$("rate").value || 0);
    const deals = Math.max(0, +$("deals").value || 0);
    const commission = price * rate / 100;
    const keepOurs = commission * (100 - ours) / 100;
    const keepTheirs = commission * (100 - theirs) / 100;
    const yearly = (keepOurs - keepTheirs) * deals;
    $("o-commission").textContent = fmt(commission);
    $("o-traditional").textContent = fmt(keepTheirs);
    $("o-lionlink").textContent = fmt(keepOurs);
    $("o-per-deal").textContent = fmt(keepOurs - keepTheirs);
    $("o-year").textContent = fmt(yearly);
    $("bar-t").style.width = (100 - theirs) + "%";
    $("bar-l").style.width = (100 - ours) + "%";
  }
  root.addEventListener("input", run);
  run();
})();
