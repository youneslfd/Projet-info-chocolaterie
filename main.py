import json,time,sys,random
from fonctions import texte,intro,commencer_partie,demander_seed,creer_carte, afficher_carte,choisir_option, terminer_tour,abandonner,construire, voir_choco,deblayer,demolir,ameliorer,fin_partie_perte,recap_partie, afficher_entete, prerequis_remplis, afficher_ressources, niveau_possede, case_dans_carte, case_libre, payer, peut_payer, modif_carte, legende, definition, capacite_max
with open("info.json","r",encoding="utf-8") as info:
  info=json.load(info)
with open("joueur.json","r",encoding="utf-8") as joueur:
  joueur=json.load(joueur)
with open("batiments.json","r",encoding="utf-8") as batiment:
  batiment=json.load(batiment)
with open("evenements.json","r",encoding="utf-8") as evenements:
  evenements=json.load(evenements)

#----------------------------------------------------------------------------------
print()
print("=== La Chocolaterie du Val-Cacao ===")
joueur["ressources"]=info["ressources_depart"].copy()
choix=commencer_partie(joueur)
if choix==True:
  with open("sauvegarde.json","r",encoding="utf-8") as sauvegarde:
    sauvegarde=json.load(sauvegarde)
    joueur=sauvegarde["joueur"]
    grille=sauvegarde["grille"]
    tour_max=sauvegarde["tour_max"]
else:
  time.sleep(1)
  joueur["nom_joueur"]=intro()
  joueur["seed"]=demander_seed()
  joueur["carte_joueur"]=creer_carte(info["carte"]["lignes"],info["carte"]["colonnes"],info["carte"]["nb_ronces"])
  #là on a enregistré on va dire la grille dans le json
  # la grille c'est juste une liste de liste, c'est un truc different de l'affichage
  #là on a stocké cette grille donc la liste dans le json et mtn quand 
  #on veut l'afficher on a juste à la recuperer dans le json joueur["carte_joueur"]
  




while True:
  afficher_entete(joueur, batiment, info)
  option=choisir_option()

  if option==1:
    construire(joueur, batiment, info)

  elif option==2:
    ameliorer(joueur, batiment, info)

  elif option==3:
    demolir(joueur, batiment, info)

  elif option==4:
    deblayer(joueur, batiment, info)

  elif option==5:
    voir_choco(joueur, batiment)

  elif option==6:
    terminer_tour(joueur, batiment, evenements, info)
    joueur["tour"]+=1
    tour=joueur["tour"]
    if tour>info["tour_max"] or joueur["ressources"]["apprentis"] <= 0:
      fin_partie_perte()
      recap_partie(joueur, batiment, evenements, info)
      break

  elif option==7:
    abandonner()
    break
