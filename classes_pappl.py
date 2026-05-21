# -*- coding: utf-8 -*-
"""
Created on Thu Nov 16 17:27:44 2023

@author: ADR001
"""


import psycopg2
from psycopg2 import sql
import pandas as pd
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import *
from reportlab.pdfbase import pdfmetrics
from reportlab.platypus import *
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.lib import colors
import os
import socket


a = int(input("Utilisation de l'app en local; tapez 1 \nUtilisation de l'app à distance, tapez 0:\n"))
if a == 1:
    hostname = socket.gethostname()
        ## getting the IP address using socket.gethostbyname() method
    ip_address = socket.gethostbyname(hostname)
elif a==0:
            
        ip_address = input("Entrez l'adresse ip du local: ")
else: 
        hostname = socket.gethostname()
        ip_adress = ip_address = socket.gethostbyname(hostname)
class SQLConnector:
    def __init__(self, dbname, user, password, port):
        self.dbname = dbname
        self.user = user
        self.password = password
        ## getting the hostname by socket.gethostname() method

        self.host = ip_address
        self.port = port
        self.connection = None
        self.cursor = None

    def connect(self):
        try:
            self.connection = psycopg2.connect(
                dbname=self.dbname,
                user=self.user,
                password=self.password,
                host=self.host,
                port=self.port
            )
            self.cursor = self.connection.cursor()
            print("Connected to the database!")

        except Exception as e:
            print(f"Error: Unable to connect to the database\n{e}")

    def execute_query(self, query, parameters=None):
        try:
            if parameters:
                self.cursor.execute(query, parameters)
            else:
                self.cursor.execute(query)
    
            # Check if the query is a SELECT query
            if query.strip().upper().startswith('SELECT'):
                result = self.cursor.fetchall()
                print("Query executed successfully!")
                return result
            else:
                self.connection.commit()
                print("Query executed successfully!")
                return None  # Add this line to return something for non-SELECT queries
    
        except Exception as e:
            print(f"Error: Unable to execute query\n{e}")



    def close_connection(self):
        if self.connection:
            self.cursor.close()
            self.connection.close()
            print("Connection closed.")


class Liquide:
    def __init__(self, nom, temperature_K, pression, SaturationVaporPressure, densite, h, h_kcal, cp, cp_kcal, VHC, vd, cf, source):
        self.nom = nom.upper()
        self.densite = densite
        self.pression = pression
        self.temperature_K = temperature_K
        self.SpecificEnthalpy = h
        self.SpecificEnthalpy_kcal = h_kcal
        self.SpecificHeat = cp
        self.SpecificHeat_kcal = cp_kcal
        self.SaturationVaporPressure = SaturationVaporPressure
        self.VolumeHeatCapacity = VHC
        self.DynamicViscosity = vd
        self.CorrectionFactor = cf
        self.source = source
        

    def chercherLiquide(self):
        
        conn = SQLConnector(dbname = "postgres",
                        user="postgres",
                        password="123",
                        
                        port="5432")
        conn.connect()
        query = "select * from liquide where nomliquide = '" + self.nom + "' AND temperature = " + str(self.temperature_K)
        res = conn.execute_query(query)
        conn.close_connection()
        if res == []:
            print("liquide non trouvé")
            return res
        
        return res[0]
        
    def chercherDensiteLiquide(self):
        
        conn = SQLConnector(dbname = "postgres",
                        user="postgres",
                        password="123",
                        
                        port="5432")
        
        conn.connect()
        
        query = "select density from liquide where nomliquide = '" + self.nom + "' AND temperature = " + str(self.temperature_K)
        res = conn.execute_query(query)
        conn.close_connection()
        return float(res[0][0])
    
        
    def setDensite(self, val):
        self.densite = val
    
    def setSource(self,src):
        self.source = src
    
    
    def ajouterLiquide(self):
        conn = SQLConnector(dbname = "postgres",
                        user="postgres",
                        password="123",
                        
                        port="5432")
        
        conn.connect()
        if self.source.lower() == "null":
            query = "INSERT INTO liquide VALUES ( '" + self.nom + "' , " + str(self.temperature_K) + "," + str(self.pression) + "," + str(self.SaturationVaporPressure) + ", " + str(self.densite) + ", " + str(self.SpecificEnthalpy) + ", " + str(self.SpecificEnthalpy_kcal) + ", " + str(self.SpecificHeat) +", " + str(self.SpecificHeat_kcal)+ ", " + str(self.VolumeHeatCapacity) + ", " + str(self.DynamicViscosity) + ", " + str(self.CorrectionFactor) + ", " + self.source + ")"
        else:
            query = "INSERT INTO liquide VALUES ( '" + self.nom + "' , " + str(self.temperature_K) + "," + str(self.pression) + "," + str(self.SaturationVaporPressure) + ", " + str(self.densite) + ", " + str(self.SpecificEnthalpy) + ", " + str(self.SpecificEnthalpy_kcal) + ", " + str(self.SpecificHeat) +", " + str(self.SpecificHeat_kcal)+ ", " + str(self.VolumeHeatCapacity) + ", " + str(self.DynamicViscosity) + ", " + str(self.CorrectionFactor) + ", '" + self.source + "')"

        
        print(query)
        conn.execute_query(query)
        conn.close_connection()

    def mettreAJour(self, colonne, valeur ):
        conn = SQLConnector(dbname = "postgres",
                        user="postgres",
                        password="123",
                        
                        port="5432")
        conn.connect()
        if colonne != "source":
            query = "UPDATE liquide SET "+ colonne +" = " + str(valeur) + " WHERE nomliquide = '"+ self.nom + "' AND temperature = " + str(self.temperature_K)
        elif colonne == "source" and valeur.lower() == "null":
            query = "UPDATE liquide SET "+ colonne +" = " + str(valeur) + " WHERE nomliquide = '"+ self.nom + "' AND temperature = " + str(self.temperature_K)
        else:
            query = "UPDATE liquide SET "+ colonne +" = '" + str(valeur) + "' WHERE nomliquide = '"+ self.nom + "' AND temperature = " + str(self.temperature_K)

        conn.execute_query(query)
        conn.close_connection()

   
    def getDensite(self):
        return self.densite
    def getSource(self):
        return self.source





class MesurePorosite:
    def __init__(self, nom_liquide, masse_seche, masse_mouillee, masse_f_sec, masse_f_mouille, T_l, Dfil):
        self.nom_liquide = nom_liquide
        self.masseSeche = masse_seche
        self.masseMouillee = masse_mouillee
        self.masseFilSec = masse_f_sec
        self.masseFilMouille = masse_f_mouille
        self.TempLiq = T_l
        self.densiteFil = Dfil

    def calculerPorosite(self):
        liq = Liquide(self.nom_liquide, self.TempLiq, None, None, None, None, None, None, None ,None ,None, None, None)
        dens_liq = liq.chercherDensiteLiquide()
        DensiteSsPriseEncompteFil = self.masseSeche * dens_liq /(self.masseSeche - self.masseMouillee)
        MasseMouilleeSansFil = self.masseMouillee - self.masseFilSec
        Volume = (self.masseSeche - self.masseMouillee)/dens_liq
        VolumeFilMouille = self.masseFilMouille/self.densiteFil
        MassefilMouille = self.masseFilMouille - VolumeFilMouille*dens_liq
        ForceMouille = self.masseMouillee - self.masseFilSec - MassefilMouille
        
        


    def afficheMesure(self):
        print("porosité calculée:", self.calculerPorosite())




from reportlab.pdfgen import canvas

class Rapport:

    def __init__(self, chemin_fichier, projet, nom_prenom_societe, date, piece, resultat_calcul, liquide, densite):
        self.chemin_fichier = chemin_fichier
        self.projet = projet
        self.nom_prenom_societe = nom_prenom_societe
        self.date = date
        self.resultat_calcul = resultat_calcul
        self.piece = piece
        self.liquide = liquide
        self.densite = densite
        self.version = "1.0.0"
    def generer(self, contexte, temp_ambiante, data1, data2, chemin_image, chemin_certificat):
        
        
        
        print("Début de la génération du rapport")
        print(f"Chemin du fichier PDF : {self.chemin_fichier}")
        pdf = canvas.Canvas(self.chemin_fichier, pagesize=A4)
        print("Ajout de la page 1 et 2")
        self.ajouter_page1_2(pdf, chemin_certificat)
        print("Ajout de la page 3")
        self.ajouter_page_3(pdf, contexte)
        print("Ajout de la page 4 et 5")
        self.ajouter_page_4(pdf, chemin_image, chemin_certificat, temp_ambiante, data1, data2)
        self.ajouter_page_5(pdf, chemin_certificat)
        #self.ajouter_resultats(pdf)
        pdf.save()

        print(f"Rapport PDF généré avec succès : {self.chemin_fichier}")
        #except Exception as e:
         #   print(f"Erreur lors de la génération du rapport PDF : {str(e)}")

    def ajouter_page1_2(self, pdf, chemin_certificat):
        script_directory = os.path.dirname(os.path.abspath(__file__))

        # Construisez le chemin de l'image en utilisant le répertoire du script
        GEM = os.path.join(script_directory, "GEM.png")
        ECN = os.path.join(script_directory, "ECN.png")
        
        pdf.drawImage(GEM, 30, 750, width = 60, height = 60)
        pdf.drawImage(ECN, 520, 750, width = 60, height = 60)
        pdf.setFont("Helvetica-Bold", 24)
        pdf.drawString(240, 610, "Rapport :")
        pdf.setFont("Helvetica-Bold", 18)
        pdf.drawString(100, 580, "Estimation de la porosité via la méthode Archimède")
        pdf.setFont("Helvetica-Bold", 24)
        pdf.setFillColor((255, 0, 0),1)
        pdf.drawString(230, 520, f"Projet: {self.projet}")
        pdf.setFont("Helvetica", 9)
        pdf.setFillColor((0, 0, 0),1)
        pdf.drawString(50, 200, f"Pour: {self.nom_prenom_societe}")
        
        pdf.setFont("Helvetica", 9)

        pdf.drawString(50, 150, "Par: Tugdual Le Neel")
        
        pdf.setFont("Helvetica", 9)

        pdf.drawString(50, 120, "Ecole Centrale de Nantes")
        
        pdf.setFont("Helvetica", 9)
        
        pdf.drawString(50, 100, f"{self.date}")
        
        pdf.showPage()
        pdf.drawImage(GEM, 30, 750, width = 60, height = 60)
        pdf.drawImage(ECN, 520, 750, width = 60, height = 60)
        pdf.setFont("Helvetica-Bold", 16)
        pdf.setFillColor((0, 0, 50),1)
        
        pdf.drawString(200, 450, "Tableau de matière")
        
        pdf.setFont("Helvetica", 14)
        pdf.setFillColor((0, 0, 0),1)

        pdf.drawString(200, 430, "1. Contexte") 
                          
        pdf.drawString(200, 410, "2. Résultats d'analyse")
        
        if chemin_certificat != "":
            pdf.drawString(200, 390, "3. Annexe")
        pdf.showPage()

        
    def ajouter_page_3(self, pdf, my_text):
        script_directory = os.path.dirname(os.path.abspath(__file__))

        # Construisez le chemin de l'image en utilisant le répertoire du script
        GEM = os.path.join(script_directory, "GEM.png")
        ECN = os.path.join(script_directory, "ECN.png")
        
        pdf.drawImage(GEM, 30, 750, width = 60, height = 60)
        pdf.drawImage(ECN, 520, 750, width = 60, height = 60)
        pdf.setFont("Helvetica-Bold", 18)
        
        pdf.setFillColor((0, 0, 150),1)
        
        pdf.drawString(50, 700, "1. Contexte")
        
        if my_text is not None:
            pdf.setFont("Helvetica", 10)
            pdf.setFillColor((0, 0, 0),1)
            textobject = pdf.beginText(70, 675)
    
            max_width = 500  # Adjust this value based on your layout
    
            for line in my_text.splitlines(False):
            # Split the line into words
                words = line.split()
    
                # Initialize variables for the current line and its width
                current_line = words[0]
                print(current_line)
                current_width = pdf.stringWidth(current_line, "Helvetica", 10)
        
                # Iterate through the remaining words
                for word in words[1:]:
                    print(word)
                    # Check if adding the next word exceeds the maximum width
                    if current_width + pdf.stringWidth(" " + word, "Helvetica", 10) <= max_width:
                        # Add the word to the current line
                        current_line += " " + word
                        current_width += pdf.stringWidth(" " + word, "Helvetica", 10)
                        print(current_width)
                    else:
                        # Start a new line
                        textobject.textLine(current_line)
                        current_line = word
                        current_width = pdf.stringWidth(current_line, "Helvetica", 10)
                        print(current_width)
        
                # Add the last line
                textobject.textLine(current_line)
            pdf.drawText(textobject)
        pdf.showPage()

     
    def ajouter_page_4(self, pdf, chemin_image, chemin_certificat, temp_ambiante, data1, data2):
        script_directory = os.path.dirname(os.path.abspath(__file__))

        # Construisez le chemin de l'image en utilisant le répertoire du script
        GEM = os.path.join(script_directory, "GEM.png")
        ECN = os.path.join(script_directory, "ECN.png")
        
        pdf.drawImage(GEM, 30, 750, width = 60, height = 60)
        pdf.drawImage(ECN, 520, 750, width = 60, height = 60)
        pdf.setFont("Helvetica-Bold", 18)
        
        pdf.setFillColor((0, 0, 150),1)
        
        pdf.drawString(50, 700, "2. Résultats d'analyse") 
        
        pdf.setFont("Helvetica", 10)
        pdf.setFillColor((0, 0, 0),1)
        textobject = pdf.beginText(70, 675)

        max_width = 500  # Adjust this value based on your layout
        my_text = f"La pièce {self.piece} a été analysée. Son taux de porosité est estimé entre {self.resultat_calcul[0]} % et {self.resultat_calcul[1]} %."
        
        
        for line in my_text.splitlines(False):
        # Split the line into words
            words = line.split()

            # Initialize variables for the current line and its width
            current_line = words[0]
            print(current_line)
            current_width = pdf.stringWidth(current_line, "Helvetica", 10)
    
            # Iterate through the remaining words
            for word in words[1:]:
                print(word)
                # Check if adding the next word exceeds the maximum width
                if current_width + pdf.stringWidth(" " + word, "Helvetica", 10) <= max_width:
                    # Add the word to the current line
                    current_line += " " + word
                    current_width += pdf.stringWidth(" " + word, "Helvetica", 10)
                    print(current_width)
                else:
                    # Start a new line
                    textobject.textLine(current_line)
                    current_line = word
                    current_width = pdf.stringWidth(current_line, "Helvetica", 10)
                    print(current_width)
    
            # Add the last line
            textobject.textLine(current_line)
        pdf.drawText(textobject)
        
        if chemin_image != "":
            pdf.drawImage(chemin_image, 230, 550, width = 100, height = 100)

        pdf.setFont("Helvetica", 10)
        pdf.setFillColor((0, 0, 0),1)
        textobject = pdf.beginText(70, 500)

        
        my_text = f"L’analyse a été réalisée en utilisant la méthode d’Archimède. La pièce a été submergée dans: {self.liquide.nom}. La température ambiante été de {temp_ambiante}°C et celle du liquide à {self.liquide.temperature_K}°C"
         
         
        for line in my_text.splitlines(False):
         # Split the line into words
            words = line.split()

             # Initialize variables for the current line and its width
            current_line = words[0]
            print(current_line)
            current_width = pdf.stringWidth(current_line, "Helvetica", 10)
     
             # Iterate through the remaining words
            for word in words[1:]:
                print(word)
                # Check if adding the next word exceeds the maximum width
                if current_width + pdf.stringWidth(" " + word, "Helvetica", 10) <= max_width:
                     # Add the word to the current line
                    current_line += " " + word
                    current_width += pdf.stringWidth(" " + word, "Helvetica", 10)
                    print(current_width)
                else:
                     # Start a new line
                    textobject.textLine(current_line)
                    current_line = word
                    current_width = pdf.stringWidth(current_line, "Helvetica", 10)
                    print(current_width)
     
             # Add the last line
            textobject.textLine(current_line)
        pdf.drawText(textobject)
         
         
        pdf.drawString(70, 450, f"La densité du matériau analysé est comprise entre {self.densite[0]} kg/m3 et {self.densite[1]} kg/m3. ")

        if chemin_certificat != "":
            pdf.drawString(70, 425, "Les données font références au certificat matière en annexe ")
         

        pdf.drawString(70, 375, "La composition est la suivante : ")
        
        
        # Créer le tableau
        if data1[0] != [] and data1[1] != []:
            pdf.drawString(70, 355, "Configuration masse minimale :")

            table = Table(data1)

    # Appliquer un style au tableau
            style = TableStyle([('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                        ('GRID', (0, 0), (-1, -1), 1, colors.black)])

            table.setStyle(style)

    # Ajouter le tableau à la page PDF
            table.wrapOn(pdf, 0, 0)
            table.drawOn(pdf, 70, 305)  # Ajustez les coordonnées selon votre mise en page

        # Créer le tableau
        if data2[0] != [] and data2[1] != []:
            pdf.drawString(70, 250, "Configuration masse maximale :")

            table = Table(data2)

    # Appliquer un style au tableau
            style = TableStyle([('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                        ('GRID', (0, 0), (-1, -1), 1, colors.black)])

            table.setStyle(style)

    # Ajouter le tableau à la page PDF
            table.wrapOn(pdf, 0, 0)
            table.drawOn(pdf, 70, 200)
        pdf.drawString(70, 100, f"Utilisation de la version {self.version} de Porosité_Par_Archimède_Centrale_Nantes.exe ")
        



        # Ajoutez des sections pour chaque tableau ou graphique que
    def ajouter_page_5(self, pdf, chemin_certificat):
        
        if chemin_certificat != "":
            pdf.showPage()
            script_directory = os.path.dirname(os.path.abspath(__file__))

            # Construisez le chemin de l'image en utilisant le répertoire du script
            GEM = os.path.join(script_directory, "GEM.png")
            ECN = os.path.join(script_directory, "ECN.png")
            
            pdf.drawImage(GEM, 30, 750, width = 60, height = 60)
            pdf.drawImage(ECN, 520, 750, width = 60, height = 60)
            pdf.setFont("Helvetica-Bold", 18)
                
            pdf.setFillColor((0, 0, 150),1)
            
            pdf.drawString(50, 700, "3. Annexe")
            pdf.drawImage(chemin_certificat, 50, 150, width = 500, height = 500)
                
                

class MesureSansSubstrat(MesurePorosite):
    def __init__(self, nom_liquide, masse_seche, masse_mouillee, masse_f_sec, masse_f_mouille, T_l, Dfil, mater):
        super().__init__(nom_liquide, masse_seche, masse_mouillee, masse_f_sec, masse_f_mouille, T_l, Dfil)
        self.mater = mater
    
    def calculerPorosite(self):
        super().calculerPorosite()
        liq = Liquide(self.nom_liquide, self.TempLiq, None, None, None, None, None, None, None ,None ,None, None, None)
        dens_liq = liq.chercherDensiteLiquide()

        dens_mat = self.mater.chercherDensiteMater()
        print(dens_mat)
        DensiteSsPriseEncompteFil = self.masseSeche * dens_liq /(self.masseSeche - self.masseMouillee)
        print(DensiteSsPriseEncompteFil)
        MasseMouilleeSansFil = self.masseMouillee - self.masseFilSec
        print(MasseMouilleeSansFil)
        Volume = (self.masseSeche - self.masseMouillee)/dens_liq
        print(Volume)
        VolumeFilMouille = self.masseFilMouille/self.densiteFil
        print(VolumeFilMouille)
        MassefilMouille = self.masseFilMouille - VolumeFilMouille*dens_liq
        print(MassefilMouille)
        ForceMouille = self.masseMouillee - self.masseFilSec - MassefilMouille
        print(ForceMouille)
        ####################################################################################################
        DensiteAvecFil = self.masseSeche*dens_liq/(self.masseSeche - ForceMouille)
        print(DensiteAvecFil)
        Max = 100-(DensiteAvecFil/dens_mat[1])*100
        Min = 100-(DensiteAvecFil/dens_mat[0])*100

        return Min,Max

     


class MesureAvecSubstrat(MesurePorosite):
    def __init__(self, nom_liquide, masse_seche, masse_mouillee, masse_f_sec, masse_f_mouille, T_l, Dfil, DimSubstrat, Mater_subs):
        super().__init__(nom_liquide, masse_seche, masse_mouillee, masse_f_sec, masse_f_mouille, T_l, Dfil)
        self.DimSubstrat = DimSubstrat
        self.MaterSubstrat = Mater_subs

    def calculerPorosite(self):
       super().calculerPorosite()
       liq = Liquide(self.nom_liquide, self.TempLiq, None, None, None, None, None, None, None ,None ,None, None, None)
       dens_liq = liq.chercherDensiteLiquide()
       DensiteSsPriseEncompteFil = self.masseSeche * dens_liq /(self.masseSeche - self.masseMouillee)
       MasseMouilleeSansFil = self.masseMouillee - self.masseFilSec
       Volume = (self.masseSeche - self.masseMouillee)/dens_liq
       VolumeFilMouille = self.masseFilMouille/self.densiteFil
       MassefilMouille = self.masseFilMouille - VolumeFilMouille*dens_liq
       ForceMouille = self.masseMouillee - self.masseFilSec - MassefilMouille
       ########################################################################################################

       dens_subs = self.MaterSubstrat.chercherDensiteMater()
       VolSubs = self.DimSubstrat[0]*self.DimSubstrat[1]*self.DimSubstrat[2]/10**6
       MasseSubs = VolSubs*dens_subs[0]
       MassePieceSsSubs = self.masseSeche - MasseSubs
       ForceSubstratMouille = MasseSubs - VolSubs * dens_liq
       PieceMouilleSsSubstrat = ForceMouille - ForceSubstratMouille
       DensiteAvecFilSsSubstrat = MassePieceSsSubs * dens_liq /(MassePieceSsSubs - PieceMouilleSsSubstrat)
       Min = 100-(DensiteAvecFilSsSubstrat/dens_subs[1])*100
       Max = 100-(DensiteAvecFilSsSubstrat/dens_subs[0])*100

       return Min, Max


    # Les méthodes mettreAJour(), importer() et exporter() sont héritées de BaseDonneesLiquide
    

class Materiau:
    def __init__(self, mater_ID, nom, densite_theorique_min, densite_theorique_max, source, comp_chim):
        self.mater_ID = mater_ID
        self.nom = nom.upper()
        self.densite_theorique_min = densite_theorique_min
        self.densite_theorique_max = densite_theorique_max
        self.source = source
        self.com_chim = comp_chim
        
    
    
    def setIDmater(self):
        conn = SQLConnector(dbname = "postgres",
                        user="postgres",
                        password="123",
                        
                        port="5432")
        conn.connect()
        query = "select id from material where upper(nom) = '" + self.nom+ "'"
        res = conn.execute_query(query)
        conn.close_connection()
        self.mater_ID = res[0][0]

        
    def chercherMater(self):
     
        conn = SQLConnector(dbname = "postgres",
                        user="postgres",
                        password="123",
                        
                        port="5432")
        conn.connect()
        query = "select * from material where id = " + str(self.mater_ID)
        res = conn.execute_query(query)
        conn.close_connection()
        return res[0]
    
    def chercherDensiteMater(self):
     
        conn = SQLConnector(dbname = "postgres",
                        user="postgres",
                        password="123",
                        
                        port="5432")
        conn.connect()
        query = "select densite_theorique_min, densite_theorique_max from material where id = " + str(self.mater_ID)
        res = conn.execute_query(query)
        conn.close_connection()
        return (float(res[0][0]), float(res[0][1]))
    
    def setDensiteMater(self, val_min, val_max):
        self.densite_theorique_max = val_max
        self.densite_theorique_min = val_min
     
    
    def ajouterMateriau(self):
        conn = SQLConnector(dbname = "postgres",
                        user="postgres",
                        password="123",
                        
                        port="5432")
        conn.connect()
        if self.source.lower() == "null":
            query = "insert into  material values ( " + str(self.mater_ID) +", '"+ self.nom +"', " + str(self.densite_theorique_min) +", " + str(self.densite_theorique_max) +", " + self.source +" )"
        else:
            query = "insert into  material values ( " + str(self.mater_ID) +", '"+ self.nom +"', " + str(self.densite_theorique_min) +", " + str(self.densite_theorique_max) +", '" + self.source +"' )"
        res = conn.execute_query(query)
        conn.close_connection()
        return res
    
    def mettreAJour(self, colonne, valeur ):
        conn = SQLConnector(dbname = "postgres",
                        user="postgres",
                        password="123",
                        
                        port="5432")
        conn.connect()
        if colonne != "Source":
            query = "UPDATE material SET "+ colonne +" = " + str(valeur) + " WHERE id = "+ str(self.mater_ID)
        elif colonne == "Source" and valeur.lower() == "null":
            query = "UPDATE material SET "+ colonne +" = " + str(valeur) + " WHERE id = "+ str(self.mater_ID)
        else:
            query = "UPDATE material SET "+ colonne +" = '" + str(valeur) + "' WHERE id = "+ str(self.mater_ID)
        res = conn.execute_query(query)
        conn.close_connection()

    def calculerDensiteMoyenne(self):
        return (self.densite_theorique_min + self.densite_theorique_max) / 2
    
    
    def ajouter_comp_chim(self):
        conn = SQLConnector(dbname = "postgres",
                        user="postgres",
                        password="123",
                        
                        port="5432")
        conn.connect()
        for i in self.com_chim:
            query = "delete from materialcomposition where material_id = " + str(self.mater_ID) + " and element_id = " + str(i[0]) 
            res = conn.execute_query(query)
        
            query = "insert into materialcomposition values ("+ str(self.mater_ID) + ", " + str(i[0]) + "," + str(i[1]) + ", " + str(i[2]) + " )"
            res = conn.execute_query(query)
        conn.close_connection()

def saveDatabase(db, path):
    
    if db == "L":
        
        conn = SQLConnector(dbname = "postgres",
                        user="postgres",
                        password="123",
                        
                        port="5432")
        conn.connect()
        
        query = "select * from liquide"
        df = pd.read_sql_query(query, conn.connection)
        df.to_excel(path)
        conn.close_connection()

        
    if db == "M":
        conn = SQLConnector(dbname = "postgres",
                        user="postgres",
                        password="123",
                        
                        port="5432")
        conn.connect()
        
        query = "select * from material"
        df = pd.read_sql_query(query, conn.connection)
        df.to_excel(path)
        conn.close_connection()
        
    if db == "E":
        conn = SQLConnector(dbname = "postgres",
                        user="postgres",
                        password="123",
                        
                        port="5432")
        conn.connect()
        
        query = "select * from element"
        df = pd.read_sql_query(query, conn.connection)
        df.to_excel(path)
        conn.close_connection()
        
    if db == "C":
        conn = SQLConnector(dbname = "postgres",
                        user="postgres",
                        password="123",
                        
                        port="5432")
        conn.connect()
        
        query = "select * from materialcomposition"
        df = pd.read_sql_query(query, conn.connection)
        df.to_excel(path)
        conn.close_connection()
    
    



def getListeLiquide():
    conn = SQLConnector(dbname = "postgres",
                    user="postgres",
                    password="123",
                    
                    port="5432")
    conn.connect()
    query = "select distinct(nomliquide) from liquide"
    res = conn.execute_query(query)
    conn.close_connection()
    return [i[0] for i in res ]

def getListeLiquide_temp():
    conn = SQLConnector(dbname = "postgres",
                    user="postgres",
                    password="123",
                    
                    port="5432")
    conn.connect()
    query = "select nomliquide, temperature from liquide"
    res = conn.execute_query(query)
    conn.close_connection()
    return [(i[0],float(i[1])) for i in res]

def getListeMater():
    conn = SQLConnector(dbname = "postgres",
                    user="postgres",
                    password="123",
                    
                    port="5432")
    conn.connect()
    query = "select distinct(upper(nom)) from material"
    res = conn.execute_query(query)
    conn.close_connection()
    return [i[0] for i in res ]

def getMaxIdMater():
    conn = SQLConnector(dbname = "postgres",
                    user="postgres",
                    password="123",
                    
                    port="5432")
    conn.connect()
    query = "select max(id) from material"
    res = conn.execute_query(query)
    conn.close_connection()
    return int(res[0][0])

def getListeElem():
    conn = SQLConnector(dbname = "postgres",
                    user="postgres",
                    password="123",
                    
                    port="5432")
    conn.connect()
    query = "select distinct(abbreviation) from element"
    res = conn.execute_query(query)
    conn.close_connection()
    return [i[0] for i in res ]

def ajouterelem(nom, densite, abg):
    conn = SQLConnector(dbname = "postgres",
                    user="postgres",
                    password="123",
                    
                    port="5432")
    conn.connect()
    query = "select max(id) from element"
    res = int(conn.execute_query(query)[0][0])
    query = "insert into element values ("  + str(res+1) + ", '" + nom + "', " + str(densite) + ", '" + abg + "')"
    res = conn.execute_query(query)
    conn.close_connection()
    
def majelem(elem_id, colonne, value):
    conn = SQLConnector(dbname = "postgres",
                    user="postgres",
                    password="123",
                    
                    port="5432")
    conn.connect()
    if colonne == "densite":
        query = "update element set "+ colonne +" = " + str(value) + " WHERE id = "+ str(elem_id)
        res = conn.execute_query(query)
    else:
        query = "update element set "+ colonne +" = '" + value + "' WHERE id = "+ str(elem_id)
        res = conn.execute_query(query)
    conn.close_connection()
    
def search_id_elem(abg):
    conn = SQLConnector(dbname = "postgres",
                    user="postgres",
                    password="123",
                    
                    port="5432")
    conn.connect()
    query = "select id from element where upper(abbreviation) = '" + abg.upper() + "'"
    res = conn.execute_query(query)
    conn.close_connection()
    return int(res[0][0])

def getMaxIdelem():
    conn = SQLConnector(dbname = "postgres",
                    user="postgres",
                    password="123",
                    
                    port="5432")
    conn.connect()
    query = "select max(id) from element"
    res = conn.execute_query(query)
    conn.close_connection()
    return int(res[0][0])

def get_densite_elem(abg):
    conn = SQLConnector(dbname = "postgres",
                    user="postgres",
                    password="123",
                    
                    port="5432")
    conn.connect()
    query = "select densite from element where upper(abbreviation) = '" + abg.upper() + "'"
    res = conn.execute_query(query)
    conn.close_connection()
    return float(res[0][0])

def gettemps_liq(nom_liq):
    conn = SQLConnector(dbname = "postgres",
                    user="postgres",
                    password="123",
                    
                    port="5432")
    conn.connect()
    query = "select temperature from liquide where upper(nomliquide) = '" + nom_liq.upper() + "'"
    res = conn.execute_query(query)
    conn.close_connection()
    return [float(i[0]) for i in res]