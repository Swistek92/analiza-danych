
import intro
import calcul

liczbaPowtórzeń=4
# ograniczenie liczby powtórzeń pętli

# Steruje calym przebiegiem k-means: wczytanie, losowanie, przypisania i iteracje.
def main(print_details=True):
    print('\nLICZBA KLASTRÓW ',calcul.liczbaKlastrów)
    intro.wczytajDane()
    intro.normalizujDane()
    calcul.losujCentroidy()
    if print_details:
        calcul.wypiszCentroidy()
    calcul.przypiszKrotkomNumeryKlastrów()
    calcul.utwórzKlastry()
    if print_details:
        calcul.wypiszKlastry()
    
    repeat=0
    while repeat < liczbaPowtórzeń:
        calcul.newCentroidy()
        if print_details:
            calcul.wypiszCentroidy()
        calcul.przypiszKrotkomNumeryKlastrów()
        calcul.utwórzKlastry()
        if print_details:
            calcul.wypiszKlastry()
        repeat+=1

    return calcul.klastry


if __name__ == '__main__':
    main()

