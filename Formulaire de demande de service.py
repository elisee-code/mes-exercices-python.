# Formulaire de demande de service 
print(" Bienvenue sur notre plateforme ")
print(" Remplissez leformulaire ci desous ")
nom = input(" quel est votre nom : ")
second = input(" quel est votre second nom : ")
profession = input(" quelle etude avez vous fait ? : ")

print(" Vous avez le droit de consulter le carnet de nos offre actuellement en ligne ")
print(" 1.electronique( maintenance et reparation ")
print(" 2.electricite( installation batiments et reparation des machines electriques")
print(" 3.mecanique(maintenance et montage ")

choix = [" electronique( maintenance et reparation)"," electricite( installation batiments\
          et reparation des machines electriques) "," mecanique(maintenance et montage)"]
choix = input(" veillez faire votre choix ")
print(choix)

experience = int(input(" vous avez combien d'annees d'experience ? : "))

if experience < 5 :
    print(" desole pas accees d'experience  ")
elif choix == "1" :
    print(" bienvenue au departement d'electronique ")
    print(" votre dossier est en cours d'examen ")
elif choix == "2" : 
    print(" bienvenue au departement d'electricite ")
    print(" votre dossier est en cours d'examen ")
elif choix == "3" :
    print(" bienvenue au departement de la mecanique ")
    print(" votre dossier est en cours d'examen en attendant passez pour l'interview ")
else : print(" desole ce service n'est pas disponible sur cette plateforme\
             veillez recommencer ")


