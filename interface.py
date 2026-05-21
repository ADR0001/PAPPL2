# -*- coding: utf-8 -*-
"""
Created on Fri Dec  1 14:01:37 2023

@author: ADR001
"""

from classes_pappl import *

import tkinter as tk
from tkinter import filedialog
from tkinter import ttk
from tkinter.simpledialog import *
import numpy as np
from tkinter import filedialog
from ttkthemes import ThemedTk
from tkinter import PhotoImage

direc0 = os.path.dirname(os.path.abspath(__file__))


app = tk.Tk()
#app = ThemedTk(theme = "yaru")



style = ttk.Style(app)


# Import the tcl file



    # Créer un Canvas avec l'image comme fond


    # Afficher l'image

# Construisez le chemin de l'image en utilisant le répertoire du script
direc = os.path.join(direc0, "Forest-ttk-theme-06a9fb791507878e4b2c0082c4a04484dce33925\\Forest-ttk-theme-06a9fb791507878e4b2c0082c4a04484dce33925\\forest-light.tcl")
app.tk.call('source', direc)

# Set the theme with the theme_use method
ttk.Style().theme_use('forest-light')  # Check capitalization



screen_width = app.winfo_screenwidth()
screen_height = app.winfo_screenheight()

# Set the initial size of the window to be full screen
app.geometry(f"{screen_width}x{screen_height}")

liquides = getListeLiquide()
materiaux = getListeMater()
elements = getListeElem()

app.title("Application de mesure de porosité")


def validate_entry(input_text):

    try:
        # Try to convert the input to a float
        if input_text == "":
            return True
        float(input_text)
        return True
    except ValueError:
        # If a ValueError is raised, the input is not a valid number
        return False
    
def validate_entry_pour(input_text):

    try:
        # Try to convert the input to a float
        if input_text == "":
            return True
        
        num = float(input_text)
        
        if num > 100 or num < 0:
            return False
        
        return True
    except ValueError:
        # If a ValueError is raised, the input is not a valid number
        return False


def choix_liste(window,liste,ty):
    
    def update(data):
        lqs.delete(0,tk.END)
        for n in data:
            lqs.insert(tk.END,n)
        

    
    def fillout(e):
        
        nomL_entry.delete(0,tk.END)
        nomL_entry.insert(0,lqs.get(tk.ACTIVE))
    
    def check(e):
        typed = nomL_entry.get()
        if typed == "":
            data = liste
        else:
            data = []
            for l in liste:
                if typed.lower() in l.lower():
                    data.append(l)
        update(data)
        
    ttk.Label(window, text="Entrer le nom " + ty).pack()
    
    nomL_entry = ttk.Entry(window)
    nomL_entry.pack()
    
    lqs = tk.Listbox(window)
            
    lqs.pack()
    update(liste)

    lqs.bind("<<ListboxSelect>>", fillout)
    nomL_entry.bind('<KeyRelease>', check)
    return (nomL_entry, lqs)


def choix_liq_tem(window,liste_liq):
    liste_temp = []
    vcmd = (window.register(validate_entry), '%P')

    def update(data,listbox):
        listbox.delete(0,tk.END)
        for n in data:
            listbox.insert(tk.END,n)
    
    
    def fillout_L(e):
        nonlocal liste_temp

        nomL_entry.delete(0,tk.END)
        nomL_entry.insert(0,lqs.get(tk.ACTIVE))
        liste_temp = gettemps_liq(lqs.get(tk.ACTIVE))
        update(liste_temp,temps)
        
    def fillout_T(e):
        
        nomT_entry.delete(0,tk.END)
        nomT_entry.insert(0,temps.get(tk.ACTIVE))
    
    
    def check_L(e):
        typed = nomL_entry.get()
        if typed == "":
            data = liste_liq
        else:
            data = []
            for l in liste_liq:
                if typed.lower() in l.lower():
                    data.append(l)
        update(data,lqs)
    
    def check_T(e):
        typed = nomT_entry.get()
        if typed == "":
            data = liste_temp
        else:
            data = []
            for l in liste_temp:
                if typed in str(l):
                    data.append(l)
        update(data,temps)
        
    ttk.Label(window, text="Entrer le nom du liquide " ).pack()
    
    nomL_entry = ttk.Entry(window)
    nomL_entry.pack()
    
    lqs = tk.Listbox(window)
            
    lqs.pack()
    update(liste_liq,lqs)
    
    ttk.Label(window, text="Entrer la température (°C) du liquide choisie " ).pack()
    nomT_entry = ttk.Entry(window, validate="key", validatecommand=vcmd)
    nomT_entry.pack()
    
    temps = tk.Listbox(window)
            
    temps.pack()
    update(liste_temp,temps)
    
    temps.bind("<<ListboxSelect>>", fillout_T)
    lqs.bind("<<ListboxSelect>>", fillout_L)
    nomL_entry.bind('<KeyRelease>', check_L)
    nomT_entry.bind('<KeyRelease>', check_T)
    return (nomL_entry, lqs,nomT_entry,temps)
#############################################################################################♦#

def open_calculation_window():
    calculation_window = tk.Toplevel(app)
    calculation_window.geometry(f"{screen_width}x{screen_height}")
    
    def update_checkbutton1():
        var1.set(1)
        var2.set(0)
    
    def update_checkbutton2():
        var2.set(1)
        var1.set(0)
        
    
            
            
            
            

    # Add labels and entry widgets for user input
    vcmd = (calculation_window.register(validate_entry), '%P')
    LL = choix_liq_tem(calculation_window,liquides)
    liq = LL[0]
    temperature_l_entry = LL[2]
    #LL = choix_liste(calculation_window, liquides, "du liquide")
    #liq = LL[0]
    #tepmerature_l_entry = choix_liste(calculation_window, gettemps_liq(LL[1].get(tk.ACTIVE)), "de la temperature du liquide")[0]
    #ttk.Label(calculation_window, text="Enter Temperature du liquide en celicius:").pack()
    
    #temperature_l_entry = ttk.Entry(calculation_window, validate="key", validatecommand=vcmd)
    #temperature_l_entry.pack()
    
    ttk.Label(calculation_window, text="Enter la masse de la pièce sèche:").pack()
    M_seche_entry = ttk.Entry(calculation_window, validate="key", validatecommand=vcmd)
    M_seche_entry.pack()
    ttk.Label(calculation_window, text="Enter la masse de la pièce mouillée:").pack()
    M_mouillee_entry = ttk.Entry(calculation_window, validate="key", validatecommand=vcmd) 
    M_mouillee_entry.pack()
    ttk.Label(calculation_window, text="Enter la masse du fil sec:").pack()
    M_f_sec_entry = ttk.Entry(calculation_window, validate="key", validatecommand=vcmd)
    M_f_sec_entry.pack()
    ttk.Label(calculation_window, text="Enter la masse du fil mouillé:").pack()
    M_f_mouille_entry  = ttk.Entry(calculation_window, validate="key", validatecommand=vcmd)
    M_f_mouille_entry.pack()
    ttk.Label(calculation_window, text="Enter la densité du fil:").pack()
    Dfil_entry  = ttk.Entry(calculation_window, validate="key", validatecommand=vcmd)
    Dfil_entry.pack()
    var1 = tk.IntVar()
    var2 = tk.IntVar()
    MAS_entry = ttk.Checkbutton(calculation_window, text = "Mesure Avec Substrat", variable = var1, onvalue = 1, offvalue = 0, command = update_checkbutton1 )
    MSS_entry = ttk.Checkbutton(calculation_window, text = "Mesure Sans Substrat", variable = var2, onvalue = 1, offvalue = 0, command = update_checkbutton2)
    MSS_entry.pack()
    MAS_entry.pack()
    
    def report(nom_liq, temp_liq,res_cal, cer_dir, im_dir):
        
        ele_rep = []
        ele_per = []
        ele_per_m = []
        rep_window = tk.Toplevel(app)
        rep_window.geometry(f"{screen_width}x{screen_height}")
        text_area = None
        
        text_area = None
        
        def ajout_cer():
            nonlocal cer_dir
            cer_dir = filedialog.askopenfilename(title="Choisir le certificat", filetypes=[("Image files", "*.png;*.jpg;*.jpeg")])
            
        def ajout_im():
            nonlocal im_dir
            im_dir = filedialog.askopenfilename(title="Choisir la photo de la pièce", filetypes=[("Image files", "*.png;*.jpg;*.jpeg")])
        def ajout_cont():
            nonlocal text_area
            text_area = tk.Text(rep_window, width=40, height=20)
            text_area.pack()
            
        vcmd2 = (rep_window.register(validate_entry), '%P')
        
        lq = Liquide(nom_liq, temp_liq, None, None, None, None, None, None, None, None, None, None, None)
        
        ttk.Button(rep_window, text = "Ajouter un certificat (format image)", command = ajout_cer).pack()
        ttk.Button(rep_window, text = "Ajouter une photo de la pièce", command = ajout_im).pack()
        ttk.Button(rep_window, text = "Ajouter un contexte", command = ajout_cont).pack()
        
        ttk.Label(rep_window, text="* Enter Temperature ambiante en celicius:").pack()
        temperature_a_entry = ttk.Entry(rep_window, validate="key", validatecommand=vcmd2)
        temperature_a_entry.pack()
        
        ttk.Label(rep_window, text="* Enter le nom et le prénom de la société:").pack()
        nps = ttk.Entry(rep_window)
        nps.pack()
        
        ttk.Label(rep_window, text="* Enter le nom du projet: ").pack()
        nom_p = ttk.Entry(rep_window)
        nom_p.pack()
        
        ttk.Label(rep_window, text="* Enter le num de la pièce: ").pack()
        #, validate="key", validatecommand=vcmd2
        num_p = ttk.Entry(rep_window)
        num_p.pack()
        
        ttk.Label(rep_window, text="* Date: ").pack()
        date = ttk.Entry(rep_window)
        date.pack()
        
        
        cont = 1
        def ajouter_element():
            #rep_window.destroy()
            rep_window = tk.Toplevel(app)
            rep_window.geometry(f"{screen_width}x{screen_height}")
            vcmd7 = (rep_window.register(validate_entry_pour), '%P')

            ele = choix_liste(rep_window, elements, "de l'élément")[0]
            
            ttk.Label(rep_window, text="* Enter le pourcentage minimal de l'élément:").pack()
            per_entry = ttk.Entry(rep_window, validate="key", validatecommand=vcmd7)
            per_entry.pack()
            
            ttk.Label(rep_window, text="* Enter le pourcentage maximal de l'élément:").pack()
            per_entry_m = ttk.Entry(rep_window, validate="key", validatecommand=vcmd7)
            per_entry_m.pack()
            
            
            
            def submit():
                nonlocal cont
                try:
                    cont = 1
                    m = float(per_entry.get())
                    M = float(per_entry_m.get())
                    if  M >= m: 
                        ele_rep.append(ele.get())
                        ele_per.append(m)
                        ele_per_m.append(M)
                        rep_window.destroy()
                    else: 
                        tk.messagebox.showerror("Erreur", "pourcentage maximal inférieur au pourcentage minimal")
                        cont = 0
                except:
                    tk.messagebox.showerror("Erreur", "il faut entrer les valeurs demandées")
                    cont = 0
            
            def ajouter_autre_elem():

                submit()
                if cont:
                    ajouter_element()
                
            ttk.Button(rep_window, text = "Soumettre", command = submit).pack()
            ttk.Button(rep_window, text = "Ajouter un autre element", command = ajouter_autre_elem).pack()
        
        def generer_rapport():
                
            
            rep_dir = filedialog.askdirectory()
            rep_dir += "/rapport_" + num_p.get() + "_" + nom_p.get() +".pdf"
            print(cer_dir,im_dir)
            data1 = [ele_rep, ele_per]
            data2 = [ele_rep, ele_per_m]
            d= [0,0]
            for i in range(len(ele_rep)):
                d[0] += get_densite_elem(ele_rep[i]) * (ele_per[i]/100)
                d[1] += get_densite_elem(ele_rep[i]) * (ele_per_m[i]/100)
            r = Rapport(rep_dir, nom_p.get(), nps.get(), date.get(), num_p.get(), res_cal, lq, d)
            if text_area != None:
                r.generer(text_area.get("1.0", tk.END), float(temperature_a_entry.get()), data1, data2, im_dir, cer_dir)
            else:
                r.generer(None, float(temperature_a_entry.get()), data1, data2, im_dir, cer_dir)
            tk.messagebox.showinfo("Info", message = "Génération de rapport réussie")
            rep_window.destroy()
            #except:
             #   tk.messagebox.showerror("Erreur", message = "Génération de rapport échouée")
        
        ttk.Button(rep_window, text = "Ajouter un élément", command = ajouter_element).pack()
        ttk.Button(rep_window, text = "Générer le rapport", command = generer_rapport).pack()
        
        
        

        

    
    def PorositeAvecSubstrat(Liquide, MS, MM, MfS, MfM, Tl, Df):
        calculation_window_mas = tk.Toplevel(calculation_window)
        calculation_window_mas.geometry(f"{screen_width}x{screen_height}")
        vcmd3 = (calculation_window_mas.register(validate_entry), '%P')

        liste_mater = choix_liste(calculation_window_mas, materiaux, "du materiau")[0]
        ttk.Label(calculation_window_mas, text="Enter la longueur du substrat:").pack()
        Ls_entry = ttk.Entry(calculation_window_mas, validate="key", validatecommand=vcmd3)
        Ls_entry.pack()
        ttk.Label(calculation_window_mas, text="Enter la largeur du substrat:").pack()
        ls_entry = ttk.Entry(calculation_window_mas, validate="key", validatecommand=vcmd3)
        ls_entry.pack()
        ttk.Label(calculation_window_mas, text="Enter la hauteur du substrat:").pack()
        hs_entry = ttk.Entry(calculation_window_mas, validate="key", validatecommand=vcmd3)
        hs_entry.pack()
        
        def get_user_input_susbstrat():
            liste_mater_val = liste_mater.get()
            Ls_val = float(Ls_entry.get())
            ls_val = float(ls_entry.get())
            hs_val = float(hs_entry.get())
            
            materiau = Materiau(None, liste_mater_val, None, None, None,[])
            materiau.setIDmater()
            MAS = MesureAvecSubstrat(Liquide, MS, MM, MfS, MfM, Tl, Df, (Ls_val, ls_val, hs_val), materiau)
            continuer = 1
            try:
                x = MAS.calculerPorosite()
            except:
                tk.messagebox.showinfo(title = "Error", message =  "Erreur dans le calcul, veuillez vérifier les données entrées")
                continuer = 0
            
            if continuer:
                yn = tk.messagebox.askyesno(title = "Results", message = "Valeur de porosité (avec substrat): " + str(x[0])+ "\nValeur de porosité max (avec substrat): " + str(x[1]) + "\nVoulez vous générer un rapport sur le resultat")
                calculation_window.destroy()
                if yn : report(Liquide, Tl,x, "", "")
            
        
        ttk.Button(calculation_window_mas, text="Submit", command=get_user_input_susbstrat).pack()
        


    
    def get_user_input():
        c = 1
        try:
            temperature_l_value = float(temperature_l_entry.get())
            liquide_value = liq.get()
            M_seche_value = float(M_seche_entry.get())
            M_mouillee_value = float(M_mouillee_entry.get())
            M_f_sec_value = float(M_f_sec_entry.get())      
            M_f_mouille_value = float(M_f_mouille_entry.get())
            Dfil_value = float(Dfil_entry.get())
            MAS_value = var1.get()
            MSS_value = var2.get()
        except:
            tk.messagebox.showinfo(title = "Error", message = "Veuillez entrer des valeurs conformes")
            c = 0
    
        if c:
            if liquide_value.upper() not in liquides:
                tk.messagebox.showerror("Error", message="liquide choisi non existant dans la base de données")
                
            elif MAS_value == 1:
                
                PorositeAvecSubstrat(liquide_value.upper(), M_seche_value, M_mouillee_value, M_f_sec_value, M_f_mouille_value,temperature_l_value , Dfil_value)
            elif MAS_value == 0 :
                pld = Materiau(5, "", None, None, None,[])
                MSS = MesureSansSubstrat(liquide_value.upper(), M_seche_value, M_mouillee_value, M_f_sec_value, M_f_mouille_value, temperature_l_value , Dfil_value , pld)
                continuer = 1
                try :
                    x = MSS.calculerPorosite()
                
                except:
                    tk.messagebox.showerror("Error", message = "Erreur dans le calcul, veuillez vérifier les données entrées")
                    continuer = 0
                if continuer:
                    yn = tk.messagebox.askyesno(title = "Results", message = "Valeur de porosité min (sans substrat): " + str(x[0])+ "\nValeur de porosité max (sans substrat): " + str(x[1])+ "\nVoulez vous générer un rapport sur le resultat")
                    calculation_window.destroy()
                    if yn : report(liquide_value.upper(), temperature_l_value, x, "", "")


            
            

    ttk.Button(calculation_window, text="Submit", command=get_user_input).pack()
 
    
 
    
 
def open_modification_window():
    
    choice_window = tk.Toplevel(app)
    choice_window.geometry(f"{screen_width}x{screen_height}")
    vcmd4 = (choice_window.register(validate_entry), '%P')

    def modif_liquide():
        for widget in choice_window.winfo_children():
            widget.destroy()
        ttk.Label(choice_window, text="Modification des bases de données ", font=("Helvetica", 18)).pack(pady = 20)

        ttk.Button(choice_window, text="Materiaux", command = modif_materiau).pack(pady =10)
        ttk.Button(choice_window, text="Liquides", command = modif_liquide).pack(pady = 10)
        ttk.Button(choice_window, text="Eléments chimiques", command = modif_ele).pack(pady = 10)
        LL = choix_liq_tem(choice_window,liquides)
        liq = LL[0]
        Temperature = LL[2]
        
        liq_temp = getListeLiquide_temp()

        def effectuer_modif():
            
            m = False
            a = False
            n = liq.get().upper()
            t = Temperature.get()
            
            continuer = 1
            if t == "": 
                tk.messagebox.showinfo(title = "Error", message = "il faut nécessairement entrer une valeur de la température")
                continuer = 0
            if continuer:
                if n != "":
                    if (liq.get().upper(), float(t)) in liq_temp:
                        m = tk.messagebox.askokcancel(title = "Confirmer", message="Modifier les informations du liquide: " + n + " à la température: " + str(t))
                    else:
                        a = tk.messagebox.askokcancel(title = "Confirmer", message="Ajouter un nouveau liquide: " + n + " à la température: " + str(t))
                    
                    if m or a :
                        modif_window = tk.Toplevel(choice_window)
                        vcmd5 = (modif_window.register(validate_entry), '%P')
                        
                        ttk.Label(modif_window, text="Entrer les informations suivantes").pack()
        
                        ttk.Label(modif_window, text = "Densité - Density").pack()
                        Density = ttk.Entry(modif_window, validate="key", validatecommand=vcmd5)
                        Density.pack()
                        
                        ttk.Label(modif_window, text = "Pression - Pressure").pack()
                        Pressure= ttk.Entry(modif_window, validate="key", validatecommand=vcmd5)
                        Pressure.pack()
                        
                        ttk.Label(modif_window, text = "Enthalpie ( en kilo joules)").pack()
                        h = ttk.Entry(modif_window, validate="key", validatecommand=vcmd5)
                        h.pack()
                        
                        ttk.Label(modif_window, text = "Enthalpie ( en kilo calories)").pack()
                        hc = ttk.Entry(modif_window, validate="key", validatecommand=vcmd5)
                        hc.pack()
                        
                        ttk.Label(modif_window, text = "Capacité calorifique - Sepecific heat (en kilo joules)").pack()
                        cp = ttk.Entry(modif_window, validate="key", validatecommand=vcmd5)
                        cp.pack()
                        
                        ttk.Label(modif_window, text = "Capacité calorifique - Sepecific heat (en kilo calories)").pack()
                        cpc = ttk.Entry(modif_window, validate="key", validatecommand=vcmd5)
                        cpc.pack()
                        
                        ttk.Label(modif_window, text = "Pression de vapeur saturante - Saturation Vapor Pressure").pack()
                        pvs = ttk.Entry(modif_window, validate="key", validatecommand=vcmd5)
                        pvs.pack()
                        
                        ttk.Label(modif_window, text = "Capacité calorifique volumique - Volume heat capacity").pack()
                        cv = ttk.Entry(modif_window, validate="key", validatecommand=vcmd5)
                        cv.pack()
                        
                        ttk.Label(modif_window, text = "Viscosité dynamique - Dynamic viscosity").pack()
                        vd = ttk.Entry(modif_window, validate="key", validatecommand=vcmd5)
                        vd.pack()
                        
                        ttk.Label(modif_window, text = "Facteur de correction - Correction Factor").pack()
                        fc = ttk.Entry(modif_window, validate="key", validatecommand=vcmd5)
                        fc.pack()
                        
                        ttk.Label(modif_window, text = "Source des informations - Source of information").pack()
                        S = ttk.Entry(modif_window)
                        S.pack()
                        
                        def modif():
                            d = Density.get()
                            p = Pressure.get()
                            e = h.get()
                            ec = hc.get()
                            ca = cp.get()
                            cac = cpc.get()
                            pvse = pvs.get()
                            cav = cv.get()
                            vdy = vd.get()
                            fco = fc.get()
                            so = S.get()
                            var = [p, pvse, d, e, ec, ca, cac, cav, vdy, fco]
                            
                            
                            labels = [
                                'Pressure',
                                'Saturation Vapor Pressure',
                                'Density',
                                'Specific Enthalpy (kj)',
                                'Specific Enthalpy (kcal)',
                                'Specific Heat (kj)',
                                'Specific Heat (kcal)',
                                'Volume Heat Capacity',
                                'Dynamic Viscosity',
                                'Correction Factor', 
                            ]
                            
                            mes = ""
                            
                            if so == "": so ="Null"
                            continuer = 1
                            for i in range(len(var)):
                                try: 
                                    if var[i] == "":
                                        var[i] = "Null"
                                    else :
                                        var[i] = float(var[i])
                                except:
                                    mes += "\nThe value of " +labels[i]+ " is not valid"
                                    
                            if mes == "":
                                new_liq = Liquide(n, t, var[0], var[1], var[2], var[3], var[4], var[5], var[6], var[7], var[8], var[9], so)
                                if m:
                                    columns = [
                                        'Pressure',
                                        'SaturationVaporPressure',
                                        'Density',
                                        'SpecificEnthalpy_kj',
                                        'SpecificEnthalpy_kcal',
                                        'SpecificHeat_kj',
                                        'SpecificHeat_kcal',
                                        'VolumeHeatCapacity',
                                        'DynamicViscosity',
                                        'CorrectionFactor'
                                        ]
                                        
                                    for i in range(len(var)):
                                        if var[i] != "Null":
                                            new_liq.mettreAJour(columns[i], var[i])
                                    new_liq.mettreAJour("source", so)
                                    tk.messagebox.showinfo("info", "Mise à jour réussie")
                                    choice_window.destroy()
                                        
                                if a:
                                    new_liq.ajouterLiquide()
                                    tk.messagebox.showinfo("info", "Ajout du liquide réussie")
                                    choice_window.destroy()
                                        
                            else:
                                tk.messagebox.showerror("Error", message = mes[1:])

                    
                    ttk.Button(modif_window, text = "Submit", command = modif).pack()
                    #ttk.Button(modif_window, text = "Modifer/Ajouter la composition chimique de l'élément").pack()
                else:
                    tk.messagebox.showerror("Erreur", "il faut entrer un nom de liquide")
                    


                            
            
        ttk.Button(choice_window, text="Modifier/Ajouter les données de l'élément", command=effectuer_modif).pack()
        
        
        
    def modif_materiau():
        for widget in choice_window.winfo_children():
            widget.destroy()
        ttk.Label(choice_window, text="Modification des bases de données ", font=("Helvetica", 18)).pack(pady = 20)

        ttk.Button(choice_window, text="Materiaux", command = modif_materiau).pack(pady =10)
        ttk.Button(choice_window, text="Liquides", command = modif_liquide).pack(pady = 10)
        ttk.Button(choice_window, text="Eléments chimiques", command = modif_ele).pack(pady = 10)
        
        mater = choix_liste(choice_window, materiaux, "du materiau")[0]

        def effectuer_modif():
            
            m = False
            a = False
            n = mater.get().upper()
            #t = Temperature.get()
            

            if n != "":
                if n in materiaux:
                    m = tk.messagebox.askokcancel(title = "Confirmer", message="Modifier les informations du materiau: " + n )
                else:
                    a = tk.messagebox.askokcancel(title = "Confirmer", message="Ajouter un nouveau materiau: " + n )
                    
                if m or a :
                    modif_window = tk.Toplevel(choice_window)
                    vcmd5 = (modif_window.register(validate_entry), '%P')
                    ttk.Label(modif_window, text="Entrer les informations suivantes").pack()
        
                    ttk.Label(modif_window, text = "Densité min - Density min").pack()
                    Densitym = ttk.Entry(modif_window, validate="key", validatecommand=vcmd5)
                    Densitym.pack()
                        
                    ttk.Label(modif_window, text = "Densité max - Density max").pack()
                    DensityM= ttk.Entry(modif_window, validate="key", validatecommand=vcmd5)
                    DensityM.pack()
                        
                        
                    ttk.Label(modif_window, text = "Source des informations - Source of information").pack()
                    S = ttk.Entry(modif_window)
                    S.pack()
                        
                    def modif():
                        dm = Densitym.get()
                        dM = DensityM.get()
                        so = S.get()
                        var = [dm, dM]
                        labels = ["Densité théorique minimale", "Densité théorique maximale"]
                            
                        mes = ""
                            
                        if so == "": so ="Null"
                        continuer = 1
                        if dm > dM:
                            mes += "\n la valeur minimale de la densité est supérieure de la valeur maximale"
                        
                        for i in range(len(var)):
                            try: 
                                if var[i] == "":
                                    var[i] = "Null"
                                else :
                                    var[i] = float(var[i])
                            except:
                                mes += "\nThe value of " +labels[i]+ " is not valid"
                                    
                        if mes == "":
                            if m:
                                new_mat = Materiau(None, n, var[0], var[1], so, [])
                                new_mat.setIDmater()                                
                                columns = ['densite_theorique_min','densite_theorique_max']
                                            
                                for i in range(len(var)):
                                    if var[i] != "Null":
                                        new_mat.mettreAJour(columns[i], var[i])
                                if so!= "Null":
                                    new_mat.mettreAJour("Source", so)
                                tk.messagebox.showinfo("info", "Mise à jour réussie")
                                choice_window.destroy()
                                    
                            if a:
                                new_id = getMaxIdMater() +1
                                new_mat = Materiau(new_id, n, var[0], var[1], so, [])
                                new_mat.ajouterMateriau()
                                tk.messagebox.showinfo("info", "Ajout du materiau réussie")
                                choice_window.destroy()
                                    
                        else:
                            tk.messagebox.showerror("Error", message = mes[1:])
                        
                    ttk.Button(modif_window, text = "Submit", command = modif).pack()
            else:
                tk.messagebox.showerror("Error", message = "il faut entrer un nom de materiau")
                
                

        def effectuer_modif_chimie():
            m = False
            a = False
            n = mater.get().upper()
 
            Liste_ele_pour = []
            liste_ele = []

            if n != "":
                m = tk.messagebox.askokcancel(title = "Confirmer", message="Modifier/Ajouter la composition chimique du materiau: " + n )
                
                def choix_element():
                    modif_window2 = tk.Toplevel(choice_window)
                    modif_window2.geometry(f"{screen_width}x{screen_height}")
                    vcmd6 = (modif_window2.register(validate_entry_pour), '%P')
                    liste_element = choix_liste(modif_window2, elements , "de l'élément chimique")[0]
 
                    ttk.Label(modif_window2, text="Entrer le pourcentage min de l'élément choisi").pack()
                    pourcentage_m = ttk.Entry(modif_window2, validate="key", validatecommand=vcmd6)
                    pourcentage_m.pack()
                    
                    ttk.Label(modif_window2, text="Entrer le pourcentage max de l'élément choisi").pack()
                    pourcentage_M = ttk.Entry(modif_window2, validate="key", validatecommand=vcmd6)
                    pourcentage_M.pack()
                    
                    
                    def sub():
                        ele = liste_element.get()                                                    
                        pour = float(pourcentage_m.get())
                        Pour = float(pourcentage_M.get())
                        if ele == "":
                            tk.messagebox.showerror("Erreur", "Veuillez entrer l'abbreviation chimique d'un élèment")
                        elif ele not in elements:
                            yes = tk.messagebox.askyesno(title = "Elément non existant", message = "Souhaitez vous ajouter ce nouveau élément")
                            if yes:
                                modif_window2.destroy()
                                modif_ele()
                            else:
                                tk.messagebox.showinfo(title = "Info", message = "Arrêt de l'opération")
                                modif_window2.destroy()
                        else:
                            if Pour >= pour:
                                liste_ele.append(ele)                                                    
                                Liste_ele_pour.append((search_id_elem(ele),pour,Pour))
    
                                ok = tk.messagebox.askyesno(title = "Confirmer", message="Souhaitez vous ajouter un autre élément de la composition chimique de ce materiau " + n + " ?")
                                if ok:
    
                                    modif_window2.destroy()
                                    choix_element()
                                    
                                else :
                                    
                                    msg = "confirmer la composition chimique:\n"
                                    for indice,i in enumerate(Liste_ele_pour):
                                        msg = msg + "- " +liste_ele[indice] + "(" + str(i[1]) + ", " + str(i[2]) + " )\n"
                                    con = tk.messagebox.askokcancel(title = "Confirmer", message=msg)
                                    
                                    if con:
                                        try:
                                            mat = Materiau(0, n , 0,0, "", Liste_ele_pour)
                                            mat.setIDmater()
                                            mat.ajouter_comp_chim()
                                            tk.messagebox.showinfo("Info", "Opération réussie")
                                        except:
                                            tk.messagebox.showinfo("Erreur", "Opération échouée")
                                        
                            else:
                                tk.messagebox.showerror("Erreur","pourcentage min > pourcentage max")
                    ttk.Button(modif_window2, text = "Submit", command = sub).pack()
                        
                if m :
                    choix_element()
                                
            else:
                tk.messagebox.showinfo(title = "Error", message = "il faut choisir un materiau")
            
                                
                
                        

        ttk.Button(choice_window, text="Modifier/Ajouter les données d'un matériau", command=effectuer_modif).pack()
        ttk.Button(choice_window, text = "Modifer/Ajouter la composition chimique d'un matériau", command = effectuer_modif_chimie).pack()


    def modif_ele():
        
        for widget in choice_window.winfo_children():
            widget.destroy()
        ttk.Label(choice_window, text="Modification des bases de données ", font=("Helvetica", 18)).pack(pady = 20)

        ttk.Button(choice_window, text="Materiaux", command = modif_materiau).pack(pady =10)
        ttk.Button(choice_window, text="Liquides", command = modif_liquide).pack(pady = 10)
        ttk.Button(choice_window, text="Eléments chimiques", command = modif_ele).pack(pady = 10)
        ele = choix_liste(choice_window, elements, "de l'élément chimiquie")[0]

        def effectuer_modif():
              
            m = False
            a = False
            n = ele.get()
              #t = Temperature.get()
              

            if n != "":
                  if n in elements:
                      m = tk.messagebox.askokcancel(title = "Confirmer", message="Modifier les informations de l'élément': " + n )
                  else:
                      a = tk.messagebox.askokcancel(title = "Confirmer", message="Ajouter un nouveau élément: " + n )
                      
                  if m or a :
                      modif_window = tk.Toplevel(choice_window)
                      modif_window.geometry(f"{screen_width}x{screen_height}")
                      vcmd5 = (modif_window.register(validate_entry), '%P')

                      ttk.Label(modif_window, text="Entrer les informations suivantes").pack()
                      
                      ttk.Label(modif_window, text = "Nom").pack()
                      nom = ttk.Entry(modif_window, validate="key", validatecommand=vcmd5)
                      nom.pack()
                      
                      ttk.Label(modif_window, text = "Densité").pack()
                      Density = ttk.Entry(modif_window, validate="key", validatecommand=vcmd5)
                      Density.pack()
                          
                          
                          
                      def modif():
                          
                          d = Density.get()
                          na = nom.get()

                          mes = ""
                              
                          if na == "": na ="Null"
                          continuer = 1
                          try: 
                              if d == "":
                                  d = "Null"
                              else :
                                  d = float(d)
                          except:
                              mes += "\nThe value of density is not valid"
                                      
                          if mes == "":
                              if m:
                                  ide = search_id_elem(n)                            
                                  if d != "Null":
                                      majelem(ide, "densite" , d)
                                      
                                  if na != "Null":
                                      majelem(ide, "nom", na)
                                  tk.messagebox.showinfo("info", "Mise à jour réussie")
                                  choice_window.destroy()
                                      
                              if a:
                                  new_id = getMaxIdelem() +1
                                  ajouterelem(na, d, n)
                                  tk.messagebox.showinfo("info", "Ajout de l'élément réussie")
                                  choice_window.destroy()
                                      
                          else:
                              tk.messagebox.showerror("Erreur", mes[1:])
                          
                      ttk.Button(modif_window, text = "Submit", command = modif).pack()
            else:
                tk.messagebox.showinfo(title = "Error", message = "il faut entrer un élément")

        ttk.Button(choice_window, text = "Modifer/Ajouter les données d'un élément", command = effectuer_modif).pack()

    ttk.Label(choice_window, text="Modification des bases de données ", font=("Helvetica", 18)).pack(pady = 20)

    ttk.Button(choice_window, text="Materiaux", command = modif_materiau).pack(pady =10)
    ttk.Button(choice_window, text="Liquides", command = modif_liquide).pack(pady = 10)
    ttk.Button(choice_window, text="Eléments chimiques", command = modif_ele).pack(pady = 10)
    
    liquides = getListeLiquide()
    materiaux = getListeMater()
    
    
    
def open_import_window():
    choice_window = tk.Toplevel(app)
    choice_window.geometry(f"{screen_width}x{screen_height}")
    def import_liquide():
        download_folder = filedialog.askdirectory()
        download_folder += "/liquides.xlsx"

        try:
            saveDatabase("L", download_folder)
            tk.messagebox.showinfo("info", "Importation de la base de donnée des liquides réussie")

        except:
            tk.messagebox.showinfo("Erreur", "Importation de la base de donnée des liquides non réussie")
    
    
    def import_mater():
        download_folder = filedialog.askdirectory()
        download_folder += "/matériaux.xlsx"
        
        try:
            
            saveDatabase("M", download_folder)
            tk.messagebox.showinfo("info", "Importation de la base de donnée des materiaux réussie")
            choice_window.destroy()

        except:
            tk.messagebox.showinfo("Erreur", "Importation de la base de donnée des materiaux non réussie")
            choice_window.destroy()
            
    
    def import_ele():
        download_folder = filedialog.askdirectory()

        download_folder += "/éléments_chimiques.xlsx"
        try:
            saveDatabase("E", download_folder)
            tk.messagebox.showinfo("info", "Importation de la base de donnée des éléments chimiques réussie")
            choice_window.destroy()

        except:
            tk.messagebox.showinfo("Erreur", "Importation de la base de donnée des éléments chimiques non réussie")
            choice_window.destroy()
            
    def import_mc():
        download_folder = filedialog.askdirectory()
        download_folder += "/composition_matériaux.xlsx"

        try:
            saveDatabase("C",download_folder)
            tk.messagebox.showinfo("info", "Importation de la base de donnée de la composition des matériaux réussie")
            choice_window.destroy()

        except:
            tk.messagebox.showinfo("Erreur", "Importation de la base de donnée de la composition des matériaux non réussie")
            choice_window.destroy()
        
    ttk.Label(choice_window, text="Importation des bases de données ", font=("Helvetica", 18)).pack(pady = 100)

    liq_button = ttk.Button(choice_window, text="Liquides", command = import_liquide)
    liq_button.pack(pady = 10)
     
    mater_button = ttk.Button(choice_window, text="Materiaux", command = import_mater)
    mater_button.pack(pady = 10)
    
    ele_button = ttk.Button(choice_window, text="Eléments chimiquies", command = import_ele)
    ele_button.pack(pady = 10)
    
    mc_button = ttk.Button(choice_window, text="Composition des matériaux", command = import_mc)
    mc_button.pack(pady = 10)
         

     

ttk.Label(app, text="Application de mesure de porosité", font=("Helvetica", 18)).pack(pady = 100)



calculate_button = ttk.Button(app, text="Calculer Porosité", command = open_calculation_window)

calculate_button.pack(pady = 10)




modify_button = ttk.Button(app, text="Modifier la Base de Données", command = open_modification_window)
modify_button.pack(pady = 10)

import_button = ttk.Button(app, text="Exporter la Base de Données", command = open_import_window)
import_button.pack(pady = 10)


# Run the application
app.mainloop()