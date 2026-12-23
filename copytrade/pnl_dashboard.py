#!/usr/bin/env python3
"""
P&L-dashboard for kopihandelen -> nordnet_data/copytrade/pnl_dashboard.html
=========================================================================
Leser results.json (skrevet av paper.py) og kursfila, og viser hovedstrategiens
ekte live-handler både på papir og etter realistiske kostnader:

  kurtasje   Nordnet Mini: minstekurtasje 29 kr per ordre (0,15 % er lavere ved 10 000 kr)
  slippasje  antatt kostnad hver vei etter aksjens median dagsomsetning siste 20 dager før kjøp:
             >= 50 mill 0,05 %, >= 10 mill 0,15 %, >= 2 mill 0,30 %, ellers 0,60 %

Slippasjen er en antakelse (vi har ikke kjøps-/salgskurser), ikke målt.
Kjøres i workflowen rett etter paper.py. Én selvstendig HTML-fil uten eksterne skript.
"""
import json
import os
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT_DIR = os.path.join(ROOT, "nordnet_data", "copytrade")
PRICE_CANDIDATES = [os.path.join(ROOT, "nordnet_data", "news_ml_prices", "prices.csv"),
                    os.path.join(ROOT, "nordnet_data", "prices", "prices.csv")]
STAKE = 10_000
BROKER_MIN = 29  # Nordnet Mini, kr per ordre


def liq_slip(turnover):
    if turnover is None or not turnover == turnover:
        return 0.0060
    if turnover >= 50e6:
        return 0.0005
    if turnover >= 10e6:
        return 0.0015
    if turnover >= 2e6:
        return 0.0030
    return 0.0060


def turnover_lookup(path):
    if not path:
        return lambda tk, d: None
    px = pd.read_csv(path, usecols=lambda c: c in ("date", "ticker", "close", "volume"), parse_dates=["date"])
    px = px.dropna(subset=["close", "volume"])
    px["tv"] = px["close"] * px["volume"]
    by = {tk: g.set_index("date")["tv"].sort_index() for tk, g in px.groupby("ticker")}

    def f(tk, day):
        s = by.get(tk)
        if s is None:
            return None
        w = s[s.index < pd.Timestamp(day)].tail(20)
        return float(w.median()) if len(w) else None
    return f


def net(ret, slip):
    """Avkastning etter slippasje begge veier og minstekurtasje på kjøp og salg."""
    return (1 + ret) * (1 - slip) / (1 + slip) - 1 - 2 * BROKER_MIN / STAKE


def build(results, price_path):
    tv = turnover_lookup(price_path)
    m = results["main"]
    trades = []
    for t in m.get("live_trades", []):
        if t.get("entry_date") is None:
            continue
        turn = tv(t["ticker"], t["entry_date"])
        s = liq_slip(turn)
        nr = net(t["ret"], s)
        b = t.get("bench_ret")
        trades.append({
            "ticker": t["ticker"].replace(".OL", ""), "company": t["issuer_name"], "role": t["role"],
            "value_nok": t["value_nok"], "entry": t["entry_date"], "exit": t.get("exit_date"),
            "days": t.get("days_held"), "status": {"lukket": "lukket", "åpen": "åpen"}.get(t["status"], t["status"]),
            "ret": t["ret"], "bench": b, "excess": t.get("excess"), "pnl": t["pnl"],
            "turnover": turn, "slip": s, "net_ret": nr, "net_excess": None if b is None else nr - b,
            "net_pnl": STAKE * nr,
        })
    pending = [{"ticker": t["ticker"].replace(".OL", ""), "company": t["issuer_name"], "role": t["role"],
                "value_nok": t["value_nok"], "published": t["published"][:10]}
               for t in m.get("open", []) if t.get("status") == "venter"]

    def agg(rows, key):
        return float(sum(r[key] for r in rows))
    closed = [t for t in trades if t["status"] == "lukket"]
    opn = [t for t in trades if t["status"] == "åpen"]
    cum, c1, c2 = [], 0.0, 0.0
    for t in sorted(closed, key=lambda r: r["exit"]):
        c1 += t["pnl"]
        c2 += t["net_pnl"]
        cum.append({"date": t["exit"], "ticker": t["ticker"], "paper": c1, "net": c2})
    summary = {
        "n_closed": len(closed), "n_open": len(opn),
        "paper_closed": agg(closed, "pnl"), "net_closed": agg(closed, "net_pnl"),
        "paper_open": agg(opn, "pnl"), "net_open": agg(opn, "net_pnl"),
        "paper_avg_excess": sum(t["excess"] for t in closed) / len(closed) if closed else None,
        "net_avg_excess": sum(t["net_excess"] for t in closed) / len(closed) if closed else None,
        "winners_paper": sum(t["ret"] > 0 for t in closed), "winners_net": sum(t["net_ret"] > 0 for t in closed),
        "t_paper": m.get("live_stats", {}).get("t_stat"),
    }
    combo = results.get("combo", {}).get("stats", {})
    return {
        "generated_at": results.get("generated_at"), "price_last_date": results.get("price_last_date"),
        "paper_started_at": results.get("paper_started_at"),
        "summary": summary, "trades": trades, "pending": pending, "cum": cum,
        "strategies": [
            {"name": "Innsidekjøp, live", **m.get("live_stats", {})},
            {"name": "Innsidekjøp, backtest", **m.get("stats", {})},
            {"name": "3-stjerners brukere, live", **results.get("stars", {}).get("stats", {})},
            {"name": "Kombinert (1,5x ved stjerne-enighet)", "n": combo.get("n"), "n_open": combo.get("n_open"),
             "total_pnl": combo.get("pnl_combo"), "avg_excess": None, "t_stat": combo.get("t_diff"), "hit_rate": None},
        ],
        "equity": m.get("equity", []),
        "variants": [{"key": k, **v} for k, v in results.get("variants", {}).items()],
        "main_key": results.get("main_key"),
        "forum": results.get("forum_tests", {}).get("tests", []),
        "assumptions": {"stake": STAKE, "broker_min": BROKER_MIN,
                        "slip_tiers": "≥ 50 mill: 0,05 % · ≥ 10 mill: 0,15 % · ≥ 2 mill: 0,30 % · ellers: 0,60 % (hver vei)",
                        "price_file": os.path.relpath(price_path, ROOT) if price_path else None},
    }


def main(src=None, dst=None):
    src = src or os.path.join(OUT_DIR, "results.json")
    dst = dst or os.path.join(OUT_DIR, "pnl_dashboard.html")
    results = json.load(open(src, encoding="utf-8"))
    price_path = next((p for p in PRICE_CANDIDATES if os.path.exists(p)), None)
    data = json.dumps(build(results, price_path), ensure_ascii=False).replace("</", "<\\/")
    tpl = open(os.path.join(HERE, "pnl_dashboard_template.html"), encoding="utf-8").read()
    with open(dst, "w", encoding="utf-8") as f:
        f.write(tpl.replace("__DATA__", data))
    print(f"P&L-dashboard -> {dst} ({os.path.getsize(dst) / 1e3:.0f} kB)")


if __name__ == "__main__":
    main(*sys.argv[1:3])
