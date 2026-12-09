#!/usr/bin/env python3
"""Standalone pure-stdlib verification suite for Space Dealer Study AS-046 (16 checks).
Requires only Python 3 standard library (zero external packages)."""
from __future__ import annotations

import csv
import hashlib
import json
import math
import re
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parent

FORBIDDEN_PATTERNS = [
    r"\u2014",
    r" -- ",
    r"\b" + "r" + "tx" + r"\b",
    r"(?<!\.)\b" + "40" + "70" + r"\b(?!\.\d)",
    r"\b" + "nvi" + "dia" + r"\b",
    r"\b" + "vr" + "am" + r"\b",
    r"\b" + "cu" + "da" + r"\b",
    r"\b" + "work" + "station" + r"\b",
    r"paid " + "api",
    r"api " + "spend",
    r"\$0\." + "00",
    r"local " + "gpu",
    r"\b16 " + "gb\b",
    r"\b" + "py" + "torch" + r"\b",
    r"torch\." + "bmm",
    r"astro" + "core",
    r"astro" + "guard",
    r"gpu" + "ceratops",
    r"weird" + "zone",
    r"\b" + "spa" + "rk" + r"\b",
    r"day-" + "4",
    r"h:\\proj" + "ects",
    r"c:\\us" + "ers",
    r"zal" + "ro",
    r"app" + "data",
    r"/opt/" + "zkgolf",
]


def check(name: str, ok: bool, detail: str, results: list) -> None:
    results.append((name, bool(ok), detail))
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {name}: {detail}")


def read_csv(rel: str) -> list[dict[str, str]]:
    with (ROOT / rel).open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def fval(s: str | None) -> float:
    if s is None or s.strip() == "":
        return float("nan")
    try:
        return float(s)
    except ValueError:
        return float("nan")


def bval(s: str | None) -> bool:
    return (s or "").strip().lower() == "true"


def png_dims(p: Path) -> tuple[int, int]:
    b = p.read_bytes()
    assert b[:8] == b"\x89PNG\r\n\x1a\n"
    return struct.unpack(">II", b[16:24])


def epoch_rv_fits() -> dict[str, tuple[float, float, float]]:
    """Weighted circular-orbit fit at the fixed transit period and epoch. Returns K, error on K, phase offset (deg) per TIC."""
    summ = read_csv("tables/as046_epoch_rv_fold_summary.csv")
    meas = read_csv("tables/as046_epoch_rv_measurements.csv")
    out = {}
    for s in summ:
        period, t0 = float(s["period_d"]), float(s["t0_bjd"])
        pts = [(float(m["bjd"]), float(m["rv_kms"]), float(m["rv_err_kms"])) for m in meas if m["tic"] == s["tic"]]
        n = [[0.0] * 3 for _ in range(3)]
        y = [0.0] * 3
        basis = []
        for t, vel, e in pts:
            ph = 2 * math.pi * (t - t0) / period
            x = (1.0, math.sin(ph), math.cos(ph))
            basis.append((x, vel, e))
            for i in range(3):
                y[i] += x[i] * vel / e**2
                for j in range(3):
                    n[i][j] += x[i] * x[j] / e**2
        det = (n[0][0] * (n[1][1] * n[2][2] - n[1][2] * n[2][1]) - n[0][1] * (n[1][0] * n[2][2] - n[1][2] * n[2][0]) + n[0][2] * (n[1][0] * n[2][1] - n[1][1] * n[2][0]))
        inv = [[0.0] * 3 for _ in range(3)]
        for i in range(3):
            for j in range(3):
                a, b = [q for q in range(3) if q != j], [c for c in range(3) if c != i]
                inv[i][j] = (-1) ** (i + j) * (n[a[0]][b[0]] * n[a[1]][b[1]] - n[a[0]][b[1]] * n[a[1]][b[0]]) / det
        beta = [sum(inv[i][j] * y[j] for j in range(3)) for i in range(3)]
        chi2 = sum(((vel - sum(beta[i] * x[i] for i in range(3))) / e) ** 2 for x, vel, e in basis)
        scale = max(1.0, math.sqrt(chi2 / (len(pts) - 3)))
        k = math.hypot(beta[1], beta[2])
        j1, j2 = beta[1] / k, beta[2] / k
        kerr = math.sqrt(j1 * j1 * inv[1][1] + 2 * j1 * j2 * inv[1][2] + j2 * j2 * inv[2][2]) * scale
        off = (math.degrees(math.atan2(-beta[2], -beta[1])) + 180.0) % 360.0 - 180.0
        out[s["tic"]] = (k, kerr, off)
    return out


def main() -> int:
    results: list[tuple[str, bool, str]] = []

    # 01. Required files present
    req = [
        "README.md",
        ".zenodo.json",
        "CITATION.cff",
        "LICENSE",
        "manifest.json",
        "verify_as046.py",
        "tables/gold12_transits_and_rv_accelerators.csv",
        "tables/as046_vari_planetary_transit_tess_vetted.csv",
        "tables/as046_trendsb1_error_scale_audit.csv",
        "tables/as046_bright_3d_accelerators_60.csv",
        "figures/fig1_transit_alias_trap_and_trendsb1_error_bug.png",
        "figures/fig2_live_tess_gaia_hot_jupiters_and_3d_accelerators.png",
        "figures/gold12_transits_accelerators_cutout_sheet.png",
    ]
    missing = [r for r in req if not (ROOT / r).is_file()]
    check("01_required_files", len(missing) == 0, f"{len(req) - len(missing)}/{len(req)} present (missing={missing})", results)

    # 02. Manifest SHA-256 integrity
    mf = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    bad_hash = []
    for entry in mf.get("files", []):
        fp = ROOT / entry["path"]
        if not fp.is_file():
            bad_hash.append(f"{entry['path']}:missing")
            continue
        got = hashlib.sha256(fp.read_bytes()).hexdigest()
        if got != entry["sha256"]:
            bad_hash.append(f"{entry['path']}:mismatch")
    check(
        "02_manifest_sha256",
        len(bad_hash) == 0 and len(mf.get("files", [])) >= 12,
        f"{len(mf.get('files', []))} files verified (bad={bad_hash})",
        results,
    )

    # 03. High-resolution 300-DPI non-empty PNG figures
    fig_ok = True
    fig_info = []
    for rel in (
        "figures/fig1_transit_alias_trap_and_trendsb1_error_bug.png",
        "figures/fig2_live_tess_gaia_hot_jupiters_and_3d_accelerators.png",
        "figures/gold12_transits_accelerators_cutout_sheet.png",
    ):
        p = ROOT / rel
        w, h = png_dims(p)
        sz = p.stat().st_size
        fig_info.append(f"{p.name}={w}x{h} ({sz // 1024}KB)")
        if w < 4500 or h < 2400 or sz < 1_000_000:
            fig_ok = False
    check("03_figures_highres", fig_ok, "; ".join(fig_info), results)

    # 04. Track A 50-target expanded TESS + 66-month Gaia DR4 vetting invariants
    vet50 = read_csv("tables/as046_vari_planetary_transit_tess_vetted.csv")
    u50 = len({int(r["source_id"]) for r in vet50})
    n_ep = sum(1 for r in vet50 if r["gaia_ep_status"] == "ok")
    t_ok = [r for r in vet50 if r["tess_status"] == "ok"]
    rec = [r for r in t_ok if r["vet_verdict"].startswith("CONFIRMED_")]
    n_exact = sum(1 for r in rec if r["period_match_class"] == "EXACT_1P")
    n_alias = len(rec) - n_exact
    n_hj = sum(1 for r in rec if "HOT_JUPITER" in r["vet_verdict"])
    n_ov50 = sum(1 for r in vet50 if bval(r["in_published_registry_204"]) or bval(r["in_as034_troi"]))
    ok_ta50 = (
        len(vet50) == 50 and u50 == 50 and n_ep == 50 and len(t_ok) == 29
        and len(rec) == 14 and n_exact == 4 and n_alias == 10 and n_hj == 3 and n_ov50 == 0
    )
    check(
        "04_tracka_50_vetting_and_alias_rate",
        ok_ta50,
        f"N=50 (Gaia66m={n_ep}/50, TESS_ok={len(t_ok)}/50, recovered={len(rec)}/29 [48.3%], aliased={n_alias}/{len(rec)} [71.4%], new_HJs={n_hj}, reg/AS034_ov={n_ov50})",
        results,
    )

    # 05. Track A Three Rescued Brand-New Hot Jupiter Candidates
    gold = read_csv("tables/gold12_transits_and_rv_accelerators.csv")
    by_g = {int(r["source_id"]): r for r in gold}
    hj1 = by_g.get(6787513534299672576)  # TIC 89358360
    hj2 = by_g.get(2919051402923769728)  # TIC 53689408
    hj3 = by_g.get(413428264820304896)   # TIC 332154665
    hj_ok = (
        all(x is not None for x in (hj1, hj2, hj3))
        and abs(fval(hj1["true_period_d"]) - 3.373564) < 0.001 and fval(hj1["tess_snr"]) > 35.0 and fval(hj1["dil_21as"]) < 1.01
        and abs(fval(hj2["true_period_d"]) - 3.774558) < 0.001 and fval(hj2["tess_snr"]) > 25.0 and fval(hj2["gaia66m_snr"]) > 7.5 and fval(hj2["flat_ratio_t23_t14"]) > 0.65 and abs(fval(hj2["tess_sec_snr"])) < 2.0
        and abs(fval(hj3["true_period_d"]) - 3.948571) < 0.001 and fval(hj3["tess_snr"]) > 30.0 and fval(hj3["gaia66m_snr"]) > 15.0 and fval(hj3["mandel_agol_b"]) < 0.20 and fval(hj3["flat_ratio_t23_t14"]) > 0.75
        and all(x["exofop_tois_ctois"] == "0/0" and x["nss_type"] == "" for x in (hj1, hj2, hj3))
    )
    check(
        "05_tracka_three_transit_candidates_photometry",
        hj_ok,
        f"TIC89358360 P={hj1['true_period_d']}d ({hj1['tess_snr']}s); TIC53689408 P={hj2['true_period_d']}d ({hj2['tess_snr']}s, Gaia={hj2['gaia66m_snr']}s, flat={hj2['flat_ratio_t23_t14']}); TIC332154665 P={hj3['true_period_d']}d ({hj3['tess_snr']}s, Gaia={hj3['gaia66m_snr']}s, b={hj3['mandel_agol_b']})" if all(x is not None for x in (hj1, hj2, hj3)) else "missing",
        results,
    )

    # 06. Track A Resolution of TIC 95249565 0.26% vs 1.66% Discrepancy (1/3xP Sub-Harmonic Trap)
    t95 = by_g.get(3067326490162444160)
    ok_95 = (
        t95 is not None
        and abs(fval(t95["gaia_vpt_period_d"]) - 5.33248) < 0.001
        and abs(fval(t95["true_period_d"]) - 15.99814) < 0.01
        and abs(fval(t95["true_period_d"]) / fval(t95["gaia_vpt_period_d"]) - 3.0) < 0.01
        and fval(t95["dil_21as"]) <= 1.001
        and fval(t95["gaia66m_snr"]) > 18.0
        and t95["nss_type"] == "SB1"
        and fval(t95["nss_k1_kms"]) > 15.0
    )
    check(
        "06_tic95249565_third_harmonic_resolution",
        ok_95,
        f"TIC 95249565: P_vpt={t95['gaia_vpt_period_d']}d -> P_true={t95['true_period_d']}d (3.00x), dil_21\"={t95['dil_21as']}, NSS={t95['nss_type']}(K1={t95['nss_k1_kms']}km/s), Gaia66m={t95['gaia66m_snr']}s" if t95 else "missing",
        results,
    )

    # 07. Track B Complete Bright (G < 10.5, N = 16,099) & All-G (N = 79,653) TrendSB1 Error-Scale Audit
    aud = read_csv("tables/as046_trendsb1_error_scale_audit.csv")
    br_all = {r["solution_type"]: r for r in aud if r["scope"] == "BRIGHT_G_LT_10P5_ALL_DEG"}
    br_deg = {(r["solution_type"], int(r["degree_of_trend"])): r for r in aud if r["scope"] == "BRIGHT_G_LT_10P5"}
    ag_rows = [r for r in aud if r["scope"] == "ALL_SKY_ALL_G"]
    n_bright_tot = sum(int(r["n_stars"]) for r in br_all.values())
    n_allg_tot = sum(int(r["n_stars"]) for r in ag_rows)
    r_tsb = br_all.get("TrendSB1")
    r_k1 = br_all.get("TrendSB1ScanAngleK1")
    r_k12 = br_all.get("TrendSB1ScanAngleK12")
    overall_ratio = fval(r_tsb["mean_err_ms_yr"]) / fval(r_k1["mean_err_ms_yr"]) if (r_tsb and r_k1) else 0.0
    deg_ratios = [
        fval(br_deg[("TrendSB1", d)]["mean_err_ms_yr"]) / fval(br_deg[("TrendSB1ScanAngleK1", d)]["mean_err_ms_yr"])
        for d in (1, 2, 3, 4)
    ]
    s5_tot = sum(int(r["n_snr_ge5"]) for r in br_all.values())
    s5_sa = int(r_k1["n_snr_ge5"]) + int(r_k12["n_snr_ge5"])
    s10_tot = sum(int(r["n_snr_ge10"]) for r in br_all.values())
    s10_sa = int(r_k1["n_snr_ge10"]) + int(r_k12["n_snr_ge10"])
    ok_aud = (
        n_bright_tot == 16099 and n_allg_tot == 79653
        and int(r_tsb["n_stars"]) == 15526 and int(r_k1["n_stars"]) == 549 and int(r_k12["n_stars"]) == 12
        and 21.0 <= overall_ratio <= 21.5
        and min(deg_ratios) >= 17.0 and max(deg_ratios) <= 28.0
        and 100.0 * s5_sa / s5_tot >= 91.0 and 100.0 * s10_sa / s10_tot >= 97.5
        and int(round(fval(r_tsb["n_3d_astro"]))) == 9459
    )
    check(
        "07_trackb_trendsb1_error_scale_trap",
        ok_aud,
        f"Bright N={n_bright_tot}, All-G N={n_allg_tot}; err ratio={overall_ratio:.2f}x (d=1..4: {[round(x,1) for x in deg_ratios]}); SNR>=5 SA={100*s5_sa/s5_tot:.2f}%, SNR>=10 SA={100*s10_sa/s10_tot:.2f}%; 3D-confirmed TrendSB1={r_tsb['n_3d_astro']}/15526 ({r_tsb['pct_3d_astro']}%)",
        results,
    )

    # 08. Track B 60-Row Enriched Bright 3D Accelerator Catalog Invariants
    b60 = read_csv("tables/as046_bright_3d_accelerators_60.csv")
    u60 = len({int(r["source_id"]) for r in b60})
    n_t50 = sum(1 for r in b60 if r["solution_type"] == "TrendSB1")
    n_k10 = sum(1 for r in b60 if r["solution_type"] == "TrendSB1ScanAngleK1")
    n_3d60 = sum(1 for r in b60 if not math.isnan(fval(r["astro_accel_sig"])))
    n_ov60 = sum(1 for r in b60 if bval(r["in_published_registry_204"]))
    ids60 = {int(r["source_id"]) for r in b60}
    tb_gold_ids = {int(r["source_id"]) for r in gold if r["track"] == "Track_B_RV_3D_Accelerator"}
    check(
        "08_trackb_bright_60_catalog",
        len(b60) == 60 and u60 == 60 and n_t50 == 50 and n_k10 == 10 and n_3d60 >= 48 and n_ov60 == 0 and tb_gold_ids.issubset(ids60),
        f"rows=60 (TrendSB1={n_t50}, ScanAngleK1={n_k10}, 3D_astro={n_3d60}/60, reg_ov={n_ov60}, all 6 Gold B inside)",
        results,
    )

    # 09. Track B Exoplanet Catch: TOI-6560.01 (HD 129159) Exposed as >=0.80 M_sun Outer Binary
    g7 = by_g.get(6222783501616560384)
    ok_toi = (
        g7 is not None
        and "TOI-6560.01" in g7["designation"]
        and fval(g7["phot_g_mean_mag"]) < 9.60
        and fval(g7["rv_accel_ms_yr"]) > 5900.0
        and fval(g7["rv_accel_snr"]) < 4.0
        and fval(g7["m2_min_5au_msun"]) >= 0.79
        and int(g7["n_nbr_10as"]) == 0
    )
    check(
        "09_toi6560_outer_binary_exposed",
        ok_toi,
        f"TOI-6560.01: G={g7['phot_g_mean_mag']}, a_RV=+{g7['rv_accel_ms_yr']} m/s/yr (nominal {g7['rv_accel_snr']}s), M2_min(5AU)={g7['m2_min_5au_msun']} M_sun, n_10\"={g7['n_nbr_10as']}" if g7 else "missing",
        results,
    )

    # 10. Track B Headline 3D-Confirmed Accelerators (HD 69602, HD 139487, HD 106431, HD 127031)
    g8 = by_g.get(1031585281176938752)   # HD 69602
    g9 = by_g.get(6238552976558668672)   # HD 139487
    g10 = by_g.get(3584249959129425408)  # HD 106431
    g11 = by_g.get(1176289395167915264)  # HD 127031
    ok_tb4 = (
        all(x is not None for x in (g8, g9, g10, g11))
        and fval(g8["astro_accel_sig"]) > 150.0 and fval(g8["rv_accel_snr"]) < 4.5 and fval(g8["m2_min_5au_msun"]) > 0.39
        and fval(g9["astro_accel_sig"]) > 110.0 and "1eRASS" in g9["erass_name"] and fval(g9["log_lx_erg_s"]) > 30.0
        and fval(g10["astro_accel_sig"]) > 110.0 and fval(g10["distance_pc"]) < 120.0 and fval(g10["g_minus_w1"]) < 1.25
        and fval(g11["astro_accel_sig"]) > 77.0 and fval(g11["rv_accel_snr"]) < 3.0 and int(g11["n_nbr_10as"]) == 0
    )
    check(
        "10_trackb_3d_confirmed_flagships",
        ok_tb4,
        f"HD69602={g8['astro_accel_sig']}s; HD139487={g9['astro_accel_sig']}s+eRASS1(logLx={g9['log_lx_erg_s']}); HD106431={g10['astro_accel_sig']}s(113pc,G-W1={g10['g_minus_w1']}); HD127031={g11['astro_accel_sig']}s" if all(x is not None for x in (g8, g9, g10, g11)) else "missing",
        results,
    )

    # 11. Track B Textbook Benchmark Proof: 21.3 pc X-Ray SB* HD 120690 Trapped at Nominal 2.79 sigma
    g12 = by_g.get(6190970133395598208)
    ok_b12 = (
        g12 is not None
        and "HD 120690" in g12["designation"]
        and g12["classification"] == "BENCHMARK_SB_TRAP_PROOF"
        and fval(g12["distance_pc"]) < 22.0
        and fval(g12["ruwe"]) > 80.0
        and fval(g12["rv_accel_snr"]) < 3.0
        and "1eRASS" in g12["erass_name"]
    )
    check(
        "11_hd120690_benchmark_trap_proof",
        ok_b12,
        f"HD 120690: d={g12['distance_pc']}pc, G={g12['phot_g_mean_mag']}, RUWE={g12['ruwe']}, a_RV={g12['rv_accel_ms_yr']} m/s/yr, nominal SNR={g12['rv_accel_snr']}s, X={g12['erass_name']}" if g12 else "missing",
        results,
    )

    # 12. Gold 12 Sky Atlas Schema, Uniqueness, 6+6 Track Balance, Zero Registry/AS-034 Overlaps
    gids = {int(r["source_id"]) for r in gold}
    req_gcols = {"source_id", "ra", "dec", "designation", "phot_g_mean_mag", "distance_pc", "headline", "layman_summary", "cutout_pixel_std"}
    has_gcols = req_gcols.issubset(set(gold[0].keys())) if gold else False
    coords_ok = all(0.0 <= fval(r["ra"]) <= 360.0 and -90.0 <= fval(r["dec"]) <= 90.0 for r in gold)
    n_ta = sum(1 for r in gold if r["track"] == "Track_A_Transit_Rescue")
    n_tb = sum(1 for r in gold if r["track"] == "Track_B_RV_3D_Accelerator")
    n_reg_g = sum(1 for r in gold if bval(r["in_published_registry_204"]) or bval(r["in_as034_troi"]))
    non_empty_text = all(len(r["headline"].strip()) >= 20 and len(r["layman_summary"].strip()) >= 60 for r in gold)
    check(
        "12_gold12_sky_atlas_schema_and_balance",
        len(gold) == 12 and len(gids) == 12 and has_gcols and coords_ok and n_ta == 6 and n_tb == 6 and n_reg_g == 0 and non_empty_text,
        f"rows=12 (TrackA={n_ta}, TrackB={n_tb}), Sky Atlas cols OK, 0 registry/AS034 overlaps",
        results,
    )

    # 13. Gold 12 Non-Blank Optical Cutouts (min pixel_std >= 45.0 >> 10.0 gate)
    min_std = min(fval(r["cutout_pixel_std"]) for r in gold)
    n_ok_cut = sum(1 for r in gold if fval(r["cutout_pixel_std"]) >= 10.0 and r["cutout_survey"].strip() != "")
    check(
        "13_gold12_cutouts_nonblank",
        n_ok_cut == 12 and min_std >= 45.0,
        f"12/12 non-blank 30x30 arcsec optical cutouts (min pixel_std={min_std:.2f} >> 10.0 gate)",
        results,
    )

    # 14. Metadata Files (.zenodo.json & CITATION.cff) Valid & Properly Attributed
    zen = json.loads((ROOT / ".zenodo.json").read_text(encoding="utf-8"))
    cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    meta_ok = (
        zen.get("license") == "MIT"
        and zen["creators"][0]["name"] == "Russell, Sean"
        and "Slop Dealer Research Institute" in zen["creators"][0]["affiliation"]
        and "family-names: Russell" in cff
        and "given-names: Sean" in cff
        and "as-046" in cff
        and "space-dealer-dr4-planetary-transits-and-rv-trend-trap" in cff
    )
    check("14_metadata_integrity", meta_ok, "Zenodo JSON and CITATION.cff valid for Sean Russell / AS-046 / MIT", results)

    # 15. Strict LF Line Endings Across All Text Files in Publication Pack
    crlf_files = []
    for p in sorted([q for q in ROOT.rglob("*") if ".git" not in q.parts]):
        if p.is_file() and (p.name == "LICENSE" or p.suffix.lower() in {".md", ".json", ".cff", ".csv", ".py"}):
            if b"\r" in p.read_bytes():
                crlf_files.append(p.relative_to(ROOT).as_posix())
    check("15_lf_line_endings", len(crlf_files) == 0, f"CRLF files={crlf_files}", results)

    # 16. Zero Forbidden Tokens / Em-Dashes / Hardware or Internal Codename Leaks
    leaks = []
    for p in sorted([q for q in ROOT.rglob("*") if ".git" not in q.parts]):
        if p.is_file() and (p.name == "LICENSE" or p.suffix.lower() in {".md", ".json", ".cff", ".csv", ".py"}):
            if p.name == "verify_as046.py":
                continue
            txt = p.read_text(encoding="utf-8")
            for pat in FORBIDDEN_PATTERNS:
                if re.search(pat, txt, flags=re.IGNORECASE):
                    leaks.append(f"{p.relative_to(ROOT).as_posix()}:{pat}")
    check("16_publication_hygiene", len(leaks) == 0, f"0 forbidden tokens across all pack files (leaks={leaks})", results)

    # 17-19. Epoch radial-velocity test added with the 9 December 2026 correction
    fits = epoch_rv_fits()
    summ = {r["tic"]: r for r in read_csv("tables/as046_epoch_rv_fold_summary.csv")}
    refit_ok = set(fits) == set(summ) and len(fits) == 3 and all(abs(fits[t][0] - fval(summ[t]["k_kms"])) < 0.05 and abs(fits[t][1] - fval(summ[t]["k_err_kms"])) < 0.05 for t in fits)
    check("17_epoch_rv_refit", refit_ok, "K and its error refitted from the epoch measurement table for all 3 candidates", results)
    k, ke, off = fits["53689408"]
    check("18_tic53689408_withdrawn", k / ke > 5.0 and abs(off) < 20.0, f"K = {k:.1f} +/- {ke:.1f} km/s, {off:+.0f} deg from the transit phase (not a planet)", results)
    k1, ke1, _ = fits["89358360"]
    k2, ke2, _ = fits["332154665"]
    check("19_remaining_candidates", k1 / ke1 < 2.0 and k1 + 3 * ke1 < 10.0 and k2 / ke2 < 2.0, f"TIC 89358360 K = {k1:.1f} +/- {ke1:.1f} km/s (no stellar companion); TIC 332154665 K = {k2:.1f} +/- {ke2:.1f} km/s (no constraint)", results)

    n_pass = sum(1 for _, ok, _ in results if ok)
    print(f"\nSUMMARY: {n_pass}/{len(results)} PASS")
    return 0 if n_pass == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
