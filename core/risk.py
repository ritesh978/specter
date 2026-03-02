class RiskEngine:
    def __init__(self, recon_data, correlated_data):
        self.recon = recon_data
        self.correlated = correlated_data

    def calculate(self):
        score = 0

        # Score open ports
        ports = self.recon.get("ports", [])
        score += len(ports) * 2

        # Score correlated issues
        for item in self.correlated:
            score += 5  # base web exposure
            score += len(item.get("issues", [])) * 3

        risk_level = self._categorize(score)

        return {
            "risk_score": score,
            "risk_level": risk_level
        }

    def _categorize(self, score):
        if score < 10:
            return "Low"
        elif score < 20:
            return "Medium"
        elif score < 35:
            return "High"
        else:
            return "Critical"
