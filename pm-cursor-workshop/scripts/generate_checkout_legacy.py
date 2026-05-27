#!/usr/bin/env python3
"""Generate legacy/CheckoutForm.tsx (~1900 lines) for sprint-risk demo."""

HEADER = '''/**
 * LEGACY CHECKOUT FORM — Workshop demo only.
 * Linear ticket "Add tooltip to checkout button" (1 pt) touches this file.
 * ~1900 lines; high refactor risk.
 */
import React, { useState, useCallback, useMemo, useEffect } from "react";

export interface CheckoutFormProps {
  cartId: string;
  currency: string;
  onComplete?: (orderId: string) => void;
}

type PaymentMethod = "card" | "ach" | "invoice" | "apple_pay";

interface LineItem {
  sku: string;
  qty: number;
  unitPrice: number;
}

'''

FOOTER = '''
export default CheckoutForm;

/** WKT-104: tooltip target — checkout submit button id="checkout-submit" */
'''

def field_block(n: int) -> str:
    return f"""
// --- generated section {n} (legacy cruft) ---
function _legacyHelper{n}(x: number): number {{
  let acc = 0;
  for (let i = 0; i < 12; i++) acc += (x + i) * 0.01;
  return acc;
}}

const _CONFIG_SNIPPET_{n} = {{
  taxRounding: "line",
  shippingEstimate: true,
  fraudCheckLevel: n % 3,
}};
"""


def main():
    parts = [HEADER]
    parts.append("""
export function CheckoutForm({ cartId, currency, onComplete }: CheckoutFormProps) {
  const [step, setStep] = useState(0);
  const [paymentMethod, setPaymentMethod] = useState<PaymentMethod>("card");
  const [lineItems, setLineItems] = useState<LineItem[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const subtotal = useMemo(
    () => lineItems.reduce((s, li) => s + li.qty * li.unitPrice, 0),
    [lineItems]
  );

  const handleSubmit = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const res = await fetch(`/api/carts/${cartId}/checkout`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ paymentMethod, currency, lineItems }),
      });
      if (!res.ok) throw new Error("Checkout failed");
      const data = await res.json();
      onComplete?.(data.orderId);
    } catch (e) {
      setError(e instanceof Error ? e.message : "Unknown error");
    } finally {
      setLoading(false);
    }
  }, [cartId, currency, lineItems, onComplete, paymentMethod]);

  useEffect(() => {
    fetch(`/api/carts/${cartId}/items`)
      .then((r) => r.json())
      .then(setLineItems)
      .catch(() => setError("Failed to load cart"));
  }, [cartId]);

  return (
    <div className="checkout-form legacy-checkout-root" data-cart={cartId}>
      <h2>Checkout</h2>
      {error && <p className="error">{error}</p>}
      <section aria-label="Payment method">
        <select
          value={paymentMethod}
          onChange={(e) => setPaymentMethod(e.target.value as PaymentMethod)}
        >
          <option value="card">Card</option>
          <option value="ach">ACH</option>
          <option value="invoice">Invoice</option>
          <option value="apple_pay">Apple Pay</option>
        </select>
      </section>
      <p>Subtotal: {subtotal.toFixed(2)} {currency}</p>
      <button
        id="checkout-submit"
        type="button"
        disabled={loading}
        onClick={handleSubmit}
        title=""
      >
        {loading ? "Processing…" : "Pay now"}
      </button>
    </div>
  );
}
""")

    # Pad to ~1900 lines
    for i in range(1, 130):
        parts.append(field_block(i))

    parts.append(FOOTER)

    out = "/Users/psproductperson/Github/pm-cursor-workshop/src/legacy/CheckoutForm.tsx"
    content = "\n".join(parts)
    with open(out, "w", encoding="utf-8") as f:
        f.write(content)
    line_count = content.count("\n") + 1
    print(f"Wrote {out} ({line_count} lines)")


if __name__ == "__main__":
    main()
