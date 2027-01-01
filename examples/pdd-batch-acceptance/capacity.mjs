// Generated offline from the public price table. Check describe before use.

// definitions/money.ts
var usd = (micros2) => (micros2 / 1e6).toFixed(6).replace(/\.?0+$/, "");
function micros(amount) {
  const match = /^(\d+)(?:\.(\d{1,6}))?$/.exec(amount);
  if (!match) throw new Error(`${amount} is not an amount in dollars`);
  return Number(match[1]) * 1e6 + Number((match[2] ?? "").padEnd(6, "0"));
}
var TOPUP = { minimum: 10, maximum: 1e4, presets: [10, 25, 50, 100, 500, 1e3], bonus: [{ from: 50, percent: 5 }, { from: 100, percent: 10 }, { from: 500, percent: 20 }] };
var RATES = { trial: { perMinute: 60, concurrent: 2 }, paid: { perMinute: 300, concurrent: 10 } };
var bonusPercent = (dollars, rules = TOPUP) => [...rules.bonus].sort((one, two) => two.from - one.from).find((tier) => dollars >= tier.from)?.percent ?? 0;

// packages/pages/capacity-calculator.ts
var subsidy = "pinduoduo.products.subsidy.list";
var search = "pinduoduo.products.search";
function positive(value, max = Number.MAX_SAFE_INTEGER) {
  if (!Number.isFinite(value) || value <= 0 || value > max) throw Error("Out of range");
  return value;
}
function count(value, max) {
  if (!Number.isSafeInteger(value)) throw Error("Expected a whole number");
  return positive(value, max);
}
function fund(cost, rules) {
  const whole = (n) => Number.isSafeInteger(n) && n > 0;
  if (!rules || !whole(rules.minimum) || !whole(rules.maximum) || rules.minimum > rules.maximum || !whole(rules.maximum * 1e6)) throw Error("Invalid top-up minimum or maximum");
  if (!Array.isArray(rules.bonus) || rules.bonus.some((tier) => !tier || !whole(tier.from) || !Number.isFinite(tier.percent) || tier.percent < 0 || !whole(rules.maximum * (100 + tier.percent) * 1e4))) throw Error("Invalid top-up bonus or credited amount");
  const credit = (cash) => cash * (100 + bonusPercent(cash, rules)) * 1e4;
  const full = Math.floor(cost / credit(rules.maximum));
  const rest = cost % credit(rules.maximum);
  let last = rest ? rules.minimum : 0;
  while (credit(last) < rest && last < rules.maximum) last++;
  return {
    full,
    each: rules.maximum,
    last,
    cashUsd: full * rules.maximum + last,
    unusedUsd: usd(credit(last) - rest)
  };
}
function capacity(book2, input, rules = TOPUP) {
  const { unit, count: volume, batchSize, effectivePercent, effectivePerPage } = input;
  if (!["ids", "calls", "pages"].includes(unit) || unit !== "ids" && (batchSize !== void 0 || effectivePercent !== void 0) || unit !== "pages" && effectivePerPage !== void 0) throw Error("Check units");
  const endpoint = unit === "pages" ? search : subsidy;
  const price = book2.capabilities.find((c) => c.id === endpoint)?.pricing;
  if (!price || price.per !== "call" || book2.prices.currency !== "USD") throw Error("Check public price");
  const refreshes = count(input.refreshes ?? 1);
  const size = unit === "ids" ? count(batchSize ?? 50, 50) : 1;
  const calls = count(Math.ceil(count(volume) / size) * refreshes);
  const total = count(calls * micros(price.max_charge));
  const monthlyMinutes = 30 * 24 * 60;
  const availableMinutes = positive(input.peakMinutes ?? monthlyMinutes, monthlyMinutes);
  const rpm = positive(calls / availableMinutes);
  const concurrent = input.secondsPerCall === void 0 ? null : count(Math.ceil(rpm * positive(input.secondsPerCall) / 60));
  const effective = unit === "ids" ? count(volume * refreshes) * positive(effectivePercent ?? 100, 100) / 100 : effectivePerPage === void 0 ? null : calls * positive(effectivePerPage);
  const { perMinute, concurrent: suggested } = RATES.paid;
  return {
    endpoint,
    priceBook: book2.prices.version,
    unit,
    calls,
    perCallUsd: price.max_charge,
    monthlyUsd: usd(total),
    perThousandEffectiveUsd: effective === null ? null : usd(count(Math.ceil(total * 1e3 / effective))),
    paymentScenario: fund(total, rules),
    averageRpm: calls / monthlyMinutes,
    peakRpm: rpm,
    concurrencyNeeded: concurrent,
    paidRpm: perMinute,
    suggestedConcurrency: suggested,
    aboveGuidance: rpm > perMinute || concurrent !== null && concurrent > suggested,
    note: "确认峰值时间窗、实测耗时与其他 Key 用量。并发为估算，赠额按充值时规则核对。"
  };
}

// <stdin>
var book = { "prices": { "version": null, "effective_at": null, "currency": "USD" }, "capabilities": [{ "id": "pinduoduo.products.search", "pricing": { "per": "call", "price": "0.012", "max_charge": "0.012", "charge_when_empty": "0" } }, { "id": "pinduoduo.products.subsidy.list", "pricing": { "per": "call", "price": "0.012", "max_charge": "0.012", "charge_when_empty": "0" } }] };
var estimate = (input) => capacity(book, input);
export {
  estimate
};
