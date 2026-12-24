






class vehicule:
    
    is_start = False
    speed = 0
    start_time = None
    stop_time = None
    temps_parcouru = None
    

    def __init__ (self, nom, marque, couleur, capacite, prix, cons_au_100_km, speed_max):
        self.nom = nom
        self.marque = marque
        self.couleur = couleur
        self.capacité = capacite
        self.prix = prix
        self.cons_au_100_km = cons_au_100_km
        self.carb = self.capacité
        self.speed_max = speed_max
        
        
    def update (self):
        from datetime import datetime
        temp = (datetime.now().timestamp()- self.temps_parcouru.timestamp())/3600
        dis = self.speed*temp
        cons = (dis*self.cons_au_100_km)/100
        self.carb -= cons
        
         
        
    def start(self):
        self.is_start = True
        from datetime import datetime
        self.start_time = datetime.now()
        print("le vehicule a rouler à partir de :", self.start_time)
        
        
        
    def stop(self):
        self.is_start = False
        from datetime import datetime
        self.stop_time = datetime.now()
        print("le vehicule  s'est arreter à :", self.stop_time)
        print(f"votre vehicule à rouler pendant :{self.stop_time - self.start_time}")



    def vit_demmarage (self):
        if self.is_start:
             from datetime import datetime
             temps_parcouru = datetime.now
             self.speed +=10
             print(self.speed)
        
    def accelerate (self):
        if self.speed <= self.speed_max and self.is_start:
            from datetime import datetime
            self.update()
            temps_parcouru = datetime.now           
            self.speed +=20
            print(self.speed)
        
    def ralentir (self):
        if self.speed >=0 and self.is_start:
             from datetime import datetime
             self.update()
             temps_parcouru = datetime.now
             self.speed += -15
             print(self.speed)
             
             
    #commentaire#
        
        
        
camry = vehicule("camry", "peujot", "bleu", 250, 3000000, 2, 100)
camry.start()
camry.vit_demmarage()
camry.accelerate()
camry.ralentir()
import time
time.sleep(120)
camry.stop()

