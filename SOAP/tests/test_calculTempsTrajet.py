from SOAP import calculTempsTrajet

class TestCalculTempsTrajet:
    """ Tests de la classe CalculTempsTrajet. """
    def test_res_heure_entiere(self):
        tempstrajet = calculTempsTrajet.CalculTempsTrajet.tempstrajet( None,225, 200, 30)
        assert tempstrajet == "4h"

    def test_res_inferieur_une_heure(self):
        tempstrajet = calculTempsTrajet.CalculTempsTrajet.tempstrajet(None, 30, 200, 30 )
        assert tempstrajet == "54min"


    def test_res_superieur_heure(self):
        tempstrajet = calculTempsTrajet.CalculTempsTrajet.tempstrajet( None,400, 200, 30)
        assert tempstrajet == "6h20min"



