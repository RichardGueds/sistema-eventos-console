import datetime
import os

# --- MODELO DE DADOS ---
class Event:
    CATEGORIES = ["Festa", "Evento Esportivo", "Show", "Workshop", "Congresso"]

    def __init__(self, name, address, category, date_str, description):
        self.name = name
        self.address = address
        self.category = category if category in self.CATEGORIES else "Outros"
        # Converte string para objeto datetime para cálculos precisos
        self.date = datetime.datetime.strptime(date_str, "%d/%m/%Y %H:%M")
        self.description = description

    def get_status(self):
        now = datetime.datetime.now()
        # Consideramos que um evento dura em média 3 horas para fins de "Ocorrendo agora"
        end_time = self.date + datetime.timedelta(hours=3)
        
        if now < self.date:
            return "Futuro"
        elif self.date <= now <= end_time:
            return "OCORRENDO AGORA"
        else:
            return "Encerrado"

    def to_string(self):
        return f"{self.name}|{self.address}|{self.category}|{self.date.strftime('%d/%m/%Y %H:%M')}|{self.description}"

class User:
    def __init__(self, name, email, city):
        self.name = name
        self.email = email
        self.city = city
        self.my_events = []

# --- CONTROLADOR / GESTÃO DE DADOS ---
class EventManager:
    FILE_NAME = "events.data"

    def __init__(self):
        self.all_events = []
        self.load_data()

    def add_event(self, event):
        self.all_events.append(event)
        self.save_data()

    def save_data(self):
        with open(self.FILE_NAME, "w", encoding="utf-8") as f:
            for ev in self.all_events:
                f.write(ev.to_string() + "\n")

    def load_data(self):
        if os.path.exists(self.FILE_NAME):
            with open(self.FILE_NAME, "r", encoding="utf-8") as f:
                for line in f:
                    data = line.strip().split("|")
                    if len(data) == 5:
                        ev = Event(data[0], data[1], data[2], data[3], data[4])
                        self.all_events.append(ev)

    def get_sorted_events(self):
        # Ordenação por proximidade temporal
        return sorted(self.all_events, key=lambda x: x.date)

# --- INTERFACE (VIEW) ---
def main():
    manager = EventManager()
    print("=== SISTEMA DE EVENTOS URBANOS ===")
    
    # Cadastro Simples de Usuário (Necessário 3 atributos conforme regra)
    print("\n--- Cadastro de Usuário ---")
    u_name = input("Nome: ")
    u_email = input("Email: ")
    u_city = input("Cidade: ")
    current_user = User(u_name, u_email, u_city)

    while True:
        print(f"\nUsuário: {current_user.name} | Local: {current_user.city}")
        print("1. Cadastrar Evento")
        print("2. Listar Todos os Eventos (Ordenados)")
        print("3. Meus Eventos Confirmados")
        print("4. Sair")
        
        op = input("Opção: ")

        if op == "1":
            print(f"\nCategorias: {Event.CATEGORIES}")
            name = input("Nome do Evento: ")
            addr = input("Endereço: ")
            cat = input("Categoria: ")
            date = input("Data/Hora (dd/mm/aaaa hh:mm): ")
            desc = input("Descrição: ")
            
            try:
                new_ev = Event(name, addr, cat, date, desc)
                manager.add_event(new_ev)
                print(">> Evento cadastrado e salvo com sucesso!")
            except ValueError:
                print("!! Erro no formato da data. Use dd/mm/aaaa hh:mm")

        elif op == "2":
            events = manager.get_sorted_events()
            print("\n--- Lista de Eventos ---")
            for i, ev in enumerate(events):
                status = ev.get_status()
                print(f"[{i}] {ev.name} | {ev.date} | Status: {status}")
            
            choice = input("\nDigite o número para participar (ou 'v' para voltar): ")
            if choice.isdigit():
                current_user.my_events.append(events[int(choice)])
                print(">> Presença confirmada!")

        elif op == "3":
            print("\n--- Minha Agenda ---")
            for i, ev in enumerate(current_user.my_events):
                print(f"[{i}] {ev.name} - {ev.date.strftime('%d/%m/%Y %H:%M')}")
            
            cancel = input("\nDigite o número para cancelar (ou 'v' para voltar): ")
            if cancel.isdigit():
                current_user.my_events.pop(int(cancel))
                print(">> Participação cancelada.")

        elif op == "4":
            break

if __name__ == "__main__":
    main()