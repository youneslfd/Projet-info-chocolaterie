import time,sys,random,json

def texte(message, vitesse=0.0): #0 pour les test sinon c'ets chiant c'est lent
  for lettre in message:
    sys.stdout.write(lettre)  # Écrit la lettre dans la console
    sys.stdout.flush()         # Force l'affichage immédiat sans attendre la fin de la ligne
    time.sleep(vitesse)        # Attend un court instant avant la lettre 
    "\n"

def intro():
  print()
  print("Au cœur du Val-Cacao, la vieille chocolaterie Dumont vient de fermer. Le dernier maître chocolatier est parti, laissant derrière lui trois apprentis, un peu d'argent et des terres envahies par les ronces. Le roi de Brabant visitera la vallée dans trente jours. S'il goûte vos chocolats, la Grande Boutique Royale sera à vous. Plantez, sucrez, perfectionnez vos recettes : et surtout, gardez vos apprentis.")
  print()
  print("Pour commencer cette aventure, comment voulez-vous vous appeller ? :",end=" ")
  nom_joueur=input()
  if nom_joueur=="":
    nom_joueur="Incognito"
    print("Mhhh ok...")
    time.sleep(0.05)
    print("Vous preferez rester anonyme...")
  print()
  print("Bienvenue dans l'aventure,",nom_joueur)
  return nom_joueur
    
def demander_seed():
  while True:
    seed=input("Souhaitez-vous saisir une seed (laisser vide pour aléatoire) ? :")
    if seed=="":
      print()
      print("Très bien... Vous ferez cette partie en mode aléatoire.")
      break
    try:
      seed=int(seed)
      print()
      print("Très bien... Vous ferez cette partie avec la seed :",seed)
      break
    except ValueError:
      print()
      print("Veuillez entrer une valeur correcte.")

  if seed=="":
    seed=random.randint(0, 999999)
    random.seed(seed)
    return seed
  else:
    random.seed(seed)
    return seed

def commencer_partie(joueur):
  print()
  if joueur["sauvegarde"]==True:
    while True:
      choix=input("Une sauvegarde a été trouvée, voulez-vous la charger ? (oui/non) : ")
      if choix=="non":
        print()
        print("Vous avez décidé de commencer une nouvelle partie, bon jeu ! ")
        time.sleep(0.5)
        return False
      elif choix=="oui":
        print()
        print("Vous avez décidé de continué la partie sauvegardée, bon jeu ! ")
        time.sleep(0.5)
        return True
      else:
        print()
        print("Veuillez saisir 'oui' ou 'non' :")
        print()
  
  elif joueur["sauvegarde"]==False:
    print("Aucune sauvegarde n'a été trouvée, une nouvelle partie va se lancer")

def creer_carte(lignes, colonnes, nb_ronces):
  grille=[]
  for j in range(lignes):
    ligne=[]
    for i in range(colonnes):
      ligne.append(".") #là on a crée la ligne
    grille.append(ligne)
  
  cordonnées=[]
  for j in range(lignes):
    for i in range(colonnes):
      cordonnées.append((j,i))
  choisis=random.sample(cordonnées,nb_ronces)

  for endroit in choisis:
    j=endroit[0]
    i=endroit[1]
    grille[j][i]="#"
  return grille

def afficher_carte(grille):
  print()
  print("Voici la carte du domaine sur lequel se trouve la Chocolaterie du Val-Cacao")
  print()
  entete="    "
  lignes = len(grille)
  colonnes = len(grille[0])
  for i in range(colonnes):
    entete = entete + str(i) + " "
  print(entete)
  for j in range(lignes):
    texte_ligne = "" 
    for i in range(colonnes):
        texte_ligne = texte_ligne + grille[j][i] + " "
    print(f"{j:>2}  " + texte_ligne)

def construire(joueur, batiment, info): #choisir un bâtiment, choisir une case, payer, placer


  while True:
    print("\n","Quel batiment voulez vous constuire ? Attention chaque batiment à un cout et parfois des prérequis ! :","\n")
    numero=1
    for i in batiment:
      print(numero,")"," ",i["nom"],":","Cout -",i["cout"],
            "|","Prérequis -",i["prerequis"],
            "|","Niveau max-",i["niveau_max"],
            "|","Production -",i["production"],
            "|","Consommation -",i["consommation"],
            "|","Capacité -",i["capacite"])
      numero+=1
    print("7)","Aucun/j'ai déjà construit - retourner au menu")

    print()
    print("Vos ressources actuelles : ")
    afficher_ressources(joueur, batiment, info)
    print()
    
    while True:
      construction=input(" -> ")
      try:
        construction=int(construction)
        if 1<=construction<=len(batiment)+1:
          break
        continue
      except ValueError:
        print("Veuillez entrer une valeure correcte ! ")

    if construction==len(batiment)+1:
      return
    choisi = batiment[construction - 1] #ok là on a le batiment choisi. Il manque plus qu'à faire le reste
    #on va voir quels sont les prerequis de ce batiment choisi donc choisi["prerequis"] par exemple 
    #{"atelier": 2} bref je regarde si choisi prerequis est dans joueur batiment
    #dans joueur les prerequis et les batiments sont affichés sous forme de liste de dico
    #{"id": "atelier", "niveau": 2, "ligne": 1, "colonne": 1}

    if prerequis_remplis(joueur, choisi)==True :
      if peut_payer(joueur, choisi)==True:
        while True:
          afficher_carte(joueur["carte_joueur"])
          print()
          case=input("Sur quelle case voulez-vous lancer votre chantier ? (exemple: 3 5 -> ligne 3 colonne 5) : ")
          coord=case.split() #ça va faire une liste qui separe les deux genre [3, 5]
          try:
            if len(coord)!=2: #on regarde, on essaye de voir si la liste a deux elements
              print("Il faut deux nombres separes par un espace.")
              continue 
            ligne=int(coord[0])
            colonne=int(coord[1])
            if case_dans_carte(joueur["carte_joueur"], ligne, colonne) and case_libre(joueur["carte_joueur"], ligne, colonne, ".") == True: 
              break
            print()
            print("La case n'est pas sur la carte ou la case n'est pas libre. Veuillez reéssayer.")
          except ValueError:
            print("Veuillez entrer une coodonné correcte.")
        payer(joueur, choisi)
        modif_carte(joueur["carte_joueur"], ligne, colonne, choisi["symbole"])
        joueur["batiments"].append({"id": choisi["id"], "niveau": 1, "ligne": ligne, "colonne": colonne})
        print()
        print("Vous avez placé : ", choisi["nom"],"en case",(ligne, colonne),"|","Il vous reste : ", joueur["ressources"])
      else:
        print()
        print("Désolé vos ressources actuelles ne vous permettent pas de payer cette construction...")
    else:
      print()
      print("Désolé vous n'avez pas les prérequis ou le niveau necessaire pour construire ce batiment.")

def ameliorer(joueur, batiment, info): #1choisir un bâtiment construit, payer coût × niveau visé, niveau +1
  print()
  afficher_carte(joueur["carte_joueur"])
  print()
  print("Vos ressources actuelles : ")
  afficher_ressources(joueur, batiment, info)
  print()

  if len(joueur["batiments"])==0:
     print("Vous n'avez aucun batiment disponible qui puisse être amélioré")
     return

  print("Voici la liste de vos batiments et les améliorations de niveau disponibles : ")
  print()

  numero=1
  for b in joueur["batiments"]: #dans le json joueur le batiments sont affichés sous forme {"id": labo, "niveau": 1, "ligne": ligne, "colonne": colonne}
     d=definition(batiment, b["id"])
     print(numero, "-", d["nom"],"en case",(b["ligne"], b["colonne"]),"|","Niveau actuel :",b["niveau"],"|","Niveau max :",d["niveau_max"],"|","Cout pour ameliorer :",d["cout"],"(x niveau vise)")
     numero+=1
  print(numero,"-","J'ai fini mes ameliorations, retourner au menu.")


  while True:
    print()
    amelioration=input("Quel batiment voulez vous ameliorer ? : ")
    try:
      amelioration=int(amelioration)
      if 1<=amelioration<=len(joueur["batiments"])+1:
        if amelioration==len(joueur["batiments"])+1:
           print("Aucune amelioration n'a été faite, vous êtes de retour au menu")
           return
        
        if joueur["batiments"][amelioration-1]["niveau"] >= definition(batiment, joueur["batiments"][amelioration-1]["id"])["niveau_max"]:
          print("Le niveau de ce batiment est déjà au maximum, essayez avec un autre batiment ou retourner au menu pour en construire un nouveau")
          continue

        cout = {}
        for nom in definition(batiment, joueur["batiments"][amelioration-1]["id"])["cout"]:
          cout[nom] = definition(batiment, joueur["batiments"][amelioration-1]["id"])["cout"][nom] * (joueur["batiments"][amelioration-1]["niveau"] + 1)


        if peut_payer(joueur, {"cout": cout})==True:
          payer(joueur, {"cout": cout})
          joueur["batiments"][amelioration-1]["niveau"]+=1
          print(definition(batiment,joueur["batiments"][amelioration-1]["id"])["nom"], "passe au niveau", joueur["batiments"][amelioration-1]["niveau"])
          break
        else:
          print("Désolé vous n'avez pas assez d'argent/ressources pour améliorer ce batiment...")

      else:
        print("Veuillez entrer un chiffre dans la liste")
      continue
    except ValueError:
      print("Veuillez entrer une valeur correcte.")




  """ok là le probleme c'est que avec la V1 du code ameliorer j'ai pas de cout croissant genre qui monte avec le niveau exigé donc le cout reste fixe on peut juste spam les ameliorations
    voici la v1 du code

    


  def ameliorer(joueur, batiment, info): #1choisir un bâtiment construit, payer coût × niveau visé, niveau +1
    print()
    afficher_carte(joueur["carte_joueur"])
    print()
    print("Vos ressources actuelles : ")
    afficher_ressources(joueur, batiment, info)
    print()

    if len(joueur["batiments"])==0:
      print("Vous n'avez aucun batiment disponible qui puisse être amélioré")
      return

    print("Voici la liste de vos batiments et les améliorations de niveau disponibles : ")
    print()

    numero=1
    for b in joueur["batiments"]: #dans le json joueur le batiments sont affichés sous forme {"id": labo, "niveau": 1, "ligne": ligne, "colonne": colonne}
      d=definition(batiment, b["id"])
      print(numero, "-", d["nom"],"en case",(b["ligne"], b["colonne"]),"|","Niveau actuel :",b["niveau"],"|","Niveau max :",d["niveau_max"],"|","Cout pour ameliorer :",d["cout"])
      numero+=1
    print(numero,"-","J'ai fini mes ameliorations, retourner au menu.")


    while True:
      print()
      amelioration=input("Quel batiment voulez vous ameliorer ? : ")
      try:
        amelioration=int(amelioration)
        if 1<=amelioration<=len(joueur["batiments"])+1:
          if amelioration==len(joueur["batiments"])+1:
            print("Aucune amelioration n'a été faite, vous êtes de retour au menu")
            return

          if peut_payer(joueur, definition(batiment,joueur["batiments"][amelioration-1]["id"]))==True:
            if joueur["batiments"][amelioration-1]["niveau"] >= definition(batiment, joueur["batiments"][amelioration-1]["id"])["niveau_max"]:
              print("Le niveau de ce batiment est déjà au maximum, essayez avec un autre batiment ou retourner au menu pour en construire un nouveau")
              continue
            payer(joueur, definition(batiment,joueur["batiments"][amelioration-1]["id"]))
            joueur["batiments"][amelioration-1]["niveau"]+=1
          print("Désolé vous n'avez pas assez d'argent/ressources pour améliorer ce batiment...")

        print("Veuillez entrer un chiffre dans la liste")
        continue
      except ValueError:
        print("Veuillez entrer une valeur correcte.")


  mais du coup je dois creer un dictionnaire de couts pour pouvoir multiplier par le niveau demandé et c'est plus simple pour les fonctions payer et peut payer qui demandent un dico avec une clef cout dedans


  cout = {}
  for nom in definition(batiment, joueur["batiments"][amelioration-1]["id"])["cout"]:
    cout[nom] = definition(batiment, joueur["batiments"][amelioration-1]["id"])["cout"][nom] * (joueur["batiments"][amelioration-1]["niveau"] + 1)


  pareil pour terminer le tour jpenses que c'est la meilleure methode

  pour optimiser jcrois que je peux nomer tout ça definition(batiment, joueur["batiments"][amelioration-1]["id"]) en bat directement mais on verra après si le prof demande d'optimiser
  """

def demolir(joueur, batiment, info): #2bâtiment -> remboursement 50 %
  
  afficher_carte(joueur["carte_joueur"])
  print()
  print("Vos ressources actuelles : ")
  afficher_ressources(joueur, batiment, info)
  print()
  
  if len(joueur["batiments"])==0:
     print("Vous n'avez aucun batiment disponible qui puisse être démoli...")
     return
  
  print("Voici les batiments disponibles à la démolition : ")
  print()
  
  numero=1
  for b in joueur["batiments"]: #dans le json joueur le batiments sont affichés sous forme {"id": labo, "niveau": 1, "ligne": ligne, "colonne": colonne}
    d=definition(batiment, b["id"])
    print(numero, "-", d["nom"],"en case",(b["ligne"], b["colonne"]),"|","Niveau actuel :",b["niveau"],"|","Cout de base :",d["cout"],"| Remboursement : 50% du cout x niveau")
    numero+=1
  print(numero,"-","Retourner au menu.")
  
  
  while True:
    print()
    demolition=input("Quel batiment voulez vous démolir ? : ")
    try:
      demolition=int(demolition)
      if 1<=demolition<=len(joueur["batiments"])+1:
        if demolition==len(joueur["batiments"])+1:
           print("Aucune démolition n'a été faite, vous êtes de retour au menu")
           return
  
        gain = {}
        for nom in definition(batiment, joueur["batiments"][demolition-1]["id"])["cout"]:
          gain[nom] = -round(definition(batiment, joueur["batiments"][demolition-1]["id"])["cout"][nom] * info["remboursement_demolition"] * joueur["batiments"][demolition-1]["niveau"])

        payer(joueur, {"cout": gain}) #- par - = plus voir fonction payer
        modif_carte(joueur["carte_joueur"], joueur["batiments"][demolition-1]["ligne"], joueur["batiments"][demolition-1]["colonne"], info["carte"]["symbole_vide"])
        print(definition(batiment,joueur["batiments"][demolition-1]["id"])["nom"], "demoli. Ressources :", joueur["ressources"])
        joueur["batiments"].pop(demolition-1)
        break
  
      else:
        print("Veuillez entrer un chiffre dans la liste")
      continue
    except ValueError:
      print("Veuillez entrer une valeur correcte.")

def deblayer(joueur, batiment, info): #3ronce -> payer 20, case libérée
  print()
  print("" \
    "Quelle case souhaitez vous déblayer, le cout pour enlever une ronce est de 20 écus" \
    "")
  print("Vos ressources actuelles : ")
  afficher_ressources(joueur, batiment, info)
  print()

  cout = {"argent": info["cout_deblayage"]}

  if peut_payer(joueur, {"cout": cout})==True:
    while True:
      afficher_carte(joueur["carte_joueur"])
      print()
      case=input("Sur quelle case voulez-vous enlever les ronces ? (exemple: 3 5 -> ligne 3 colonne 5) : ")
      coord=case.split() #ça va faire une liste qui separe les deux genre [3, 5]
      try:
        if len(coord)!=2: #on regarde, on essaye de voir si la liste a deux elements
          print("Il faut deux nombres separes par un espace.")
          continue 
        ligne=int(coord[0])
        colonne=int(coord[1])
        if case_dans_carte(joueur["carte_joueur"], ligne, colonne) and case_libre(joueur["carte_joueur"], ligne, colonne, info["carte"]["symbole_ronces"]) == True: 
          break
        print()
        print("La case n'est pas sur la carte ou la case n'est pas à déblayer (batiment déjà construit à cet endroit). Veuillez reéssayer.")
      except ValueError:
        print("Veuillez entrer une coodonné correcte.")
    
    payer(joueur, {"cout": cout})
    modif_carte(joueur["carte_joueur"], ligne, colonne, info["carte"]["symbole_vide"])
    print()
    print("Vous avez deblayé des ronces en case : ",(ligne, colonne),"|","Il vous reste : ", joueur["ressources"])
  else:
    print()
    print("Désolé vos ressources actuelles ne vous permettent pas de déblayer des ronces...")
    
def voir_choco(joueur, batiment): #4afficher la carte et la liste des bâtiments avec leur niveau
  print("Voici le statut actuel de votre chocolaterie :")
  afficher_carte

def terminer_tour(joueur, batiment, evenements, info): #5déclenche la résolution, puis tour +1
  #parcours joueur["batiments"] et pour chacun onretrouve sa définition avec fonction definition
  # puis on applique production * niveau et consommation * niveau
  print("Récap du tour :")

  for b in joueur["batiments"]: #on regarde chaque bat du joueur
    d = definition(batiment, b["id"]) #on va chercher ce batiment dans le vrai json batiment, ça sera le bat d
    cout = {} #on va creer un dico de couts
    for nom in d["consommation"]: #on va voir ce que chaque batiment consomme 
        cout[nom] = d["consommation"][nom] * b["niveau"] #et on ajoute ce qu'il consomme au dico cout et on regarde le nombre de ce qu'il consomme et on fait fois le niveau
    if peut_payer(joueur, {"cout": cout}) == True: #on regarde si le joueur a assez de ressources pour payer ce qu'il y a dans le dico de cout
        payer(joueur, {"cout": cout})
        for nom in d["production"]:
            joueur["ressources"][nom] += d["production"][nom] * b["niveau"] #on a pu payer dcp on ressoit les recoltes on va dire
    else:
        print(d["nom"], "est a l'arret, faute de ressources.")

  """le probleme c'est que si on a pas assez de ressources pour les apprentis ou les ateliers etc bref
  #pour tout ce qu'on doit payer bah ils vont partir ou la production s'arrete donc faut gerer ça
  #Je vais utiliser la fonction peut_payer que j'ai fait mais cette fonction demande un dictionnaire de cout car 
  #c'était pour les batiments de base donc là faut creer un dictionnaire de cout en vif pour 
  # pouvoir utliser la fonctions """

  #là on a fait la production et consommation des batiments mais faut aussi payer les apprentis 
  # et si on a de la place dcp capacité max ils peuvent s'ajouter 
  nb = joueur["ressources"]["apprentis"] #nb d'apprentis
  joueur["ressources"]["argent"] += info["apprentis"]["revenu_par_tour"] * nb #les apprentis ramenent de l'argent dcp on regarde combien et on fait *nb
  besoin = info["apprentis"]["sucre_par_tour"] * nb #mais les apprentis demandent aussi un salaire donc du sucre à chaque tour, on enleve le sucre des ressources du joueur
  #si on a assez sinon il faut enlever un apprenti, du coup on regarde de quoi ya besoin et si on a assez (ressrouces >besoin)
  if joueur["ressources"]["sucre"] >= besoin:
      joueur["ressources"]["sucre"] -= besoin #on paye
      if nb < capacite_max(joueur, batiment, info): #si on est deja au max on fait rien sinon on ramene un apprenti en plus
          joueur["ressources"]["apprentis"] += 1
          print("Un nouvel apprenti rejoint la chocolaterie.")
  else:
      joueur["ressources"]["sucre"] = 0 #ici j'ai mis à 0 pour donner le sucre qu'il reste à l'apprenti genre meme si ya pas assez le joueur retombe à 0
      joueur["ressources"]["apprentis"] -= 1
      print("Faute de sucre, un apprenti s'en va.")

  #là on va faire les evenements
  ev = info["evenements"] #on recupere les infos sur les evenements genre proba etc

  """là on va voir la proba d'un evenement à chaque tour avec info["evenements"]["proba"]
  et on prend un tirage random, on prend un chiffre random, si il est en desous de la proba on
  fait l'evenement sinon on passe et ya pas devenement donc je mets else et pas d'event et rien ne se passe
  """

  if random.random() < ev["proba_evenement"]: #le tirage se fait et si ok alors ya un evenement

      #là on va voir si c'est un evenement négatif ou positif
      proba = ev["proba_negatif_base"] + ev["proba_negatif_par_tour"] * (joueur["tour"] - 1)
      if proba > ev["proba_negatif_max"]:
        proba = ev["proba_negatif_max"]
      if random.random() < proba:
        type_voulu = "negatif"
      else:
        type_voulu = "positif"

      """ok là du coup on a la probabilité des evenements, si on a deja une grand proba, on la bloque à la proba
       max deja avec le premier if et ensuite on regarde si l'evenement sera negatif ou positif """

      possibles = [] #on va faire une liste des evenements possibles selon le nb de tour        
      poids = []   #min et le type (neg ou pos)
      for e in evenements: #pour chaque event si le type est egale au type qu'on a choisi en haut
        if e["type"] == type_voulu and e["tour_min"] <= joueur["tour"]: #et que le nombre de tour du joueur permet cet evenement
          possibles.append(e) #lors on ajoute l'evenement à la liste 
          poids.append(e["poids"]) #et le poids dans une liste poids du coup
          #le 1er event de possible correpond au 1er poid de poids[0]


      if len(possibles) > 0: #si la liste n'est pas vide donc si ya moyen d'avoir un event sinon random choice crash
        choisi = random.choices(possibles, weights=poids, k=1)[0] #là on choisi l'evenement qui aura lieu
        #en fonction des deux listes donc les event possibles et le poids
        #le [0] donne le premier et seul element que la liste renvoie vu que on veut que 1 event
        #les2 listes sont lues en parallèle le premier poids va avec le premier elemt
        #k=1 combien on en tire donc que 1 dans la liste et du coup on recupere le seul et du couple premier avec le [0]

        #partie avec les effets des evenements
        gravite = 1 + ev["gravite_par_tour"] * (joueur["tour"] - 1) #pour rendre le jeu evolutif j'ai mis la gravité qui augment donc les effets sotn de plus en plsu fort de 5%
        print("Evenement :", choisi["nom"])
        print(choisi["message"])
        for nom in choisi["effets"]: #au cas où j'ajoute plusieurs effets par event
          valeur = choisi["effets"][nom] #on copie la valeur pour eviter de modifier le dictionnaire, valeur jetable
          if valeur < 0: #il faut pas appliquer la gravité si l'effet ets posifit sinon le jeu devient de plus en plus simple
            valeur = round(valeur * gravite) #pour eviter les float et avoir par ex -5.9999 cacao etc
          joueur["ressources"][nom] += valeur
          print("  ", nom, ":", valeur)
      else:
         print("Aucun événement de ce type n'est encore possible")

  else:
      print("Rien de particulier ce tour-ci.")

  for nom in joueur["ressources"]:
    if joueur["ressources"][nom] < 0:
        joueur["ressources"][nom] = 0

def abandonner(): #6sauvegarder ou pas etc puis affichage du score
  recap_partie
  print("Etes vous sûr de vouloir abandonner")
  #plus tard, oui ou non et si oui voulez vous sauvegarder etc 

def choisir_option():
  print()
  print("1) Construire un nouveau batiment")
  print("2) Améliorer un batiment")
  print("3) Démolir un batiment")
  print("4) Deblayer un endroit avec des ronces")
  print("5) Afficher la carte et la liste des bâtiments avec leur niveau")
  print("6) Terminer le tour")
  print("7) Abandonner")
  print()

  while True:
    option=input("Option : ")
    try:
      option=int(option)
      if 1<=option<=7:
        break
      else:
        print("Veuillez entrer un chiffre correspondant")
        continue
    except ValueError:
      print("Veuillez entrer une valeur correcte.")
  return option

def fin_partie_perte():
  print("" \
  "===================================================" \
  "La partie est terminée..." \
  "Vous n'avez pas accompli votre mission à temps" \
  "===================================================")

def recap_partie(joueur, batiment, evenements, info):
  print("Voici le récapitulatif de votre partie")

def modif_carte(grille, ligne, colonne, symbole):
  grille[ligne][colonne]=symbole

def payer(joueur, choisi):
  for i in choisi["cout"]:
    joueur["ressources"][i]-=choisi["cout"][i]

def peut_payer(joueur, choisi):
  """choisi est un dictionnaire de cout
  genre il liste tout les couts du batiment choisi
  pourquon compare direct ce qu'on a à ce qu'il faut donc le cout"""
  for i in choisi["cout"]:
    if joueur["ressources"][i] < choisi["cout"][i]:
      return False
  return True

def case_libre(grille, ligne, colonne, symbole_vide):
  if grille[ligne][colonne]==symbole_vide:
    return True
  return False

def case_dans_carte(grille, ligne, colonne):
  """donc pour voir si la case saisie par le type qui joue
  est bien possible par exemple si il met une case dans la 10 eme
  ligne mais que ya que 8 lignes à la carte bah y'aura une erreur donc faut eviter ça
  true si la case est dans la carte sinon false et on redemande de choisi un bon endroit"""
  if ligne >= 0 and ligne < len(grille) and colonne >= 0 and colonne < len(grille[0]):
    return True
  return False

def niveau_possede(joueur, identifiant):
    meilleur = 0
    for b in joueur["batiments"]:
        if b["id"] == identifiant and b["niveau"] > meilleur:
            meilleur = b["niveau"]
    return meilleur

def afficher_ressources(joueur, batiment, info):
    ligne = ""
    for nom in joueur["ressources"]:
        valeur = str(joueur["ressources"][nom])
        if nom == "apprentis":
            valeur = valeur + "/" + str(capacite_max(joueur, batiment, info))
        ligne = ligne + nom + " : " + valeur + " | "
    print(ligne[:-3])

def prerequis_remplis(joueur, choisi):
    for identifiant in choisi["prerequis"]:
        if niveau_possede(joueur, identifiant) < choisi["prerequis"][identifiant]:
            return False
    return True

def afficher_entete(joueur, batiment, info):
  print()
  print("=== Tour", joueur["tour"], "/", info["tour_max"], "- La Chocolaterie du Val-Cacao (seed :", joueur["seed"],") ===")
  print()
  afficher_ressources(joueur, batiment, info)
  print()
  afficher_carte(joueur["carte_joueur"])
  print()
  legende(batiment, info)
  print()

def capacite_max(joueur, batiment, info):
    total = info["apprentis"]["capacite_depart"]
    for b in joueur["batiments"]: #chaque bat que le joueur a, on va voir son id
        d = definition(batiment, b["id"]) #d nous mene vers les infos du bat que le joueur a mais sur le json batiment
        if "apprentis" in d["capacite"]: #on cherche la capacité des dortoirs
            total = total + d["capacite"]["apprentis"] * b["niveau"]
    return total

def definition(batiment, id): #faire le pont entre les batiments dans joueur et les infos de chaque bat dans batiment json
    for b in batiment: #ça parcour chaque bat du json
        if b["id"] == id: #si l'id est celui qu'on recherche il renvoie le batiment (donc ses infos par extension)
            return b
    return None

def legende(batiment, info):
    print("Legende :")
    print()
    for b in batiment:
        print(" ", b["symbole"], "=", b["nom"])
    print(" ", info["carte"]["symbole_vide"], "= case libre")
    print(" ", info["carte"]["symbole_ronces"], "= ronces (a deblayer)")

def a_gagne(joueur, batiment):
    for b in joueur["batiments"]:
        d = definition(batiment, b["id"])
        if d.get("victoire", False) == True:
            return True
    return False

