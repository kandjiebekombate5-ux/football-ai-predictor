import math

def predict_match(home_goals, away_goals):
    """
    Estimation statistique simple à partir
    des moyennes de buts fournies.
    """

    home_goals = max(0, float(home_goals))
    away_goals = max(0, float(away_goals))

    total = home_goals + away_goals

    if total == 0:
        return {
            "message": "Données insuffisantes"
        }

    home_probability = home_goals / total * 100
    away_probability = away_goals / total * 100

    return {
        "victoire_domicile": round(home_probability, 1),
        "victoire_exterieur": round(away_probability, 1),
        "buts_estimes_domicile": home_goals,
        "buts_estimes_exterieur": away_goals,
        "total_buts_estimes": round(total, 2)
    }


if __name__ == "__main__":
    resultat = predict_match(1.5, 1.0)
    print(resultat)
