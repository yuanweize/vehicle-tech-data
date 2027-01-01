# Evidence and reproducibility

## Scope and timeline

The owner commissioned an independent review of the public N20 case and a BMW F11 N57 historical diagnostic archive on 2027-01-01. The public dataset is a deliberately bounded export: observed version strings, aggregate measurements, and check outcomes only. Raw ISTA sessions and the engineering archive remain private. The observations are not simulated; absence of raw data here means the original in-vehicle measurement itself cannot independently be repeated or revalidated from this repository alone.

- 2026-12-29: four target module version read-backs compared to target; all four matched. Eight programming transactions finished with warnings. Vehicle-level I-Step stayed F010-13-11-504. A subsequent scan contained 129 records, 35 currently present.
- The active tank level went from zero to a nonzero reading during the session, while estimated mass remained zero. On 2026-12-30, 4,890 level readings were zero; 4,347 estimated reductant range readings were 799 km. The latter is not the start-inhibit countdown. No proof of a physical repair, valid start permission, or a cause-and-effect link to software change.
- Complete vehicle safety, cooling, communications and SCR test acceptance remains pending. Model-specific diagnostics: preserve original read-only evidence; verify actual fill and quality; use manufacturer guidance for electrical inspection, pressure, heating and metering; repair the identified failure, then run manufacturer service and post-repair acceptance tests. No road test until statutory roadworthiness and safety are confirmed.

The 18-line controller component matrix is a direct projection of the 2026-12-29 saved before/after/target CSV, reread on 2027-01-01. It contains generic firmware identifiers and version metadata, no vehicle-specific configuration or executable content. All 18 matched their specified target, including unchanged items; ZGW2/SCR/DDE/DSC2 responded. DKOMBI, TMS and LHM did not respond; transport-mode and invalid cluster signals appeared across several modules, and electric fan control open circuit remained present. The scan had no fault memory erased. This is diagnostic evidence, not a transferable flash plan.

## Public N20 OBD audit

Source: [L1Star03/bmw-n20-28i-diy](https://github.com/L1Star03/bmw-n20-28i-diy/tree/main), upstream MIT license. Dataset blobs: limp `fde6db84375d77e87ff481c121be1feccb7acdbb`; later `d3c2c6d2c1232ba11a81dcb9bbf84c116785f0b0`. Values in the CSV are independently calculated aggregate results, not raw data. The sample windows are not comparable healthy-stock vs upgraded dyno runs. ECU model torque is not wheel torque, and the reported throttle channel may exceed its nominal 100% due to scaling. Engine output estimate uses T(Nm) × rpm / 9549.3 for kW; metric horsepower PS = kW / 0.73549875.

## NBT manifests

The two manifests are historical snapshots of third-party official release artifacts and SHA-256 fingerprints examined on 2026-12-31. They identify artifacts by exact URL, version and bytes where available; they do not contain the binaries. Do not mix CIC, classic NBT x86, EVO or EntryNav2 releases. Check exact documented compatibility, provenance, manufacturer precautions and physical validation before use. No distribution or endorsement is implied. Official repository links are in the manifests.

## Manufacturer references

- [BMW M Performance catalog, 2014, p.25](https://www.press.bmwgroup.com/deutschland/article/attachment/T0196270DE/286871#page=25): historical 530d automatic 190 → 210 kW, 560 → 600 Nm, with supporting components. Vehicle-specific fit and present availability unverified.
- [BMW N57TU Diesel Engine training](https://bmwtechinfo.bmwgroup.com/tech_training_manual/ST1306%20N57TU%20Diesel%20Engine.pdf) (US variant).
- [BMW SI B16 02 15](https://static.nhtsa.gov/odi/tsbs/2015/SB-10057340-8733.pdf) and [SI B16 16 14](https://static.nhtsa.gov/odi/tsbs/2014/MC-10148174-9999.pdf): model-specific software-pressure bulletins, not proof applicable to EU F11.
- [EU Directive 2014/45/EU](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02014L0045-20230520): roadworthiness inspection requirements.
