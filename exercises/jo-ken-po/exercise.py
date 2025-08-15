# Main function
def jokenpo(deck):
    player1_score = 0
    player2_score = 0

    beats = {"stone": "scissors", "scissors": "paper", "paper": "stone"}

    turn = 0  # 0 = jugador 1, 1 = jugador 2

    while len(deck) > 0:
        if turn == 0:
            card1 = select_card(deck, is_player1=True)
            if card1 is None:
                break
            turn = 1
        else:
            card2 = select_card(deck, is_player1=False)
            if card2 is None:
                break
            # Resolver ronda solo si ambos jugadores tienen carta
            if "card1" in locals():
                if card1 == card2:
                    pass  # empate
                elif beats[card1] == card2:
                    player1_score += 1
                else:
                    player2_score += 1
                del card1  # limpiar para la siguiente ronda
            turn = 0

    return player1_score - player2_score


def select_card(deck, is_player1):
    n = len(deck)

    if n >= 2:
        if is_player1:
            # Jugador 1 puede saltar o tomar la primera — aquí usamos una lógica simple: siempre salta
            deck.pop(0)  # saltar
            return deck.pop(0)  # tomar la segunda
        else:
            # Jugador 2 toma la primera carta disponible
            return deck.pop(0)

    elif n == 2:
        if is_player1:
            # toma la segunda carta (índice -2)
            return deck.pop(-2)
        else:
            # toma la última carta
            return deck.pop(-1)

    elif n == 1:
        if not is_player1:
            return deck.pop()
        else:
            return None

    else:
        return None
