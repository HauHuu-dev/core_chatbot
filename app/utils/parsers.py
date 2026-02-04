def parse_queries(text: str):
    policy = "NONE"
    market = "NONE"
    theory = "NONE"

    for line in text.splitlines():
        line = line.strip()

        if line.startswith("POLICY:") and "NONE" not in line:
            policy = line.replace("POLICY:", "").strip()

        elif line.startswith("MARKET:") and "NONE" not in line:
            market = line.replace("MARKET:", "").strip()

        elif line.startswith("THEORY:") and "NONE" not in line:
            theory = line.replace("THEORY:", "").strip()

    return policy, market, theory
