import pandas as pd
import textwrap


class QuestionBank:
    """Gerencia o carregamento e filtragem das perguntas via Pandas."""

    def __init__(self, filepath: str):
        df = pd.read_csv(filepath)
        self._questions: list[dict] = df.to_dict(orient="records")

    def get_question(self, index: int) -> dict | None:
        """Retorna a pergunta no índice dado, ou None se acabou."""
        if index < len(self._questions):
            return self._questions[index]
        return None

    def __len__(self) -> int:
        return len(self._questions)


class DimeGame:
    """Gerencia o estado completo do jogo da moeda."""

    MODE_PEDIR = 1
    MODE_DIZER_NAO = 2

    def __init__(self):
        self.coins: int = 0
        self.current_index: int = 0
        self.mode: int | None = None
        self._banks: dict[int, QuestionBank] = {}

    def load_banks(self, pedir_path: str, dizer_nao_path: str) -> None:
        """Carrega os dois bancos de perguntas."""
        self._banks[self.MODE_PEDIR] = QuestionBank(pedir_path)
        self._banks[self.MODE_DIZER_NAO] = QuestionBank(dizer_nao_path)

    def set_mode(self, mode: int) -> None:
        """Define o modo e reinicia o estado."""
        self.mode = mode
        self.coins = 0
        self.current_index = 0

    def current_question(self) -> dict | None:
        """Retorna a pergunta atual do banco ativo, ou None se acabou."""
        if self.mode is None:
            return None
        return self._banks[self.mode].get_question(self.current_index)

    def is_finished(self) -> bool:
        """Retorna True quando todas as perguntas foram respondidas."""
        if self.mode is None:
            return False
        return self.current_index >= len(self._banks[self.mode])

    def answer_yes(self) -> None:
        """Registra resposta 'sim': adiciona moeda e avança."""
        self.coins += 1
        self.current_index += 1

    def answer_no(self) -> None:
        """Registra resposta 'não': apenas avança."""
        self.current_index += 1

    def result(self) -> str:
        """Retorna a mensagem final com base no modo e na contagem de moedas."""
        if self.mode == self.MODE_PEDIR:
            if self.coins < 2:
                return "Não é o momento de pedir nada."
            elif self.coins < 4:
                return "Peça gentilmente e aceite não como resposta."
            elif self.coins < 8:
                return "Peça com confiança, mas aceite não como resposta."
            else:
                return "Peça com confiança. Não aceite não como resposta."
        elif self.mode == self.MODE_DIZER_NAO:
            if self.coins <= 2:
                return "Faça sem esperar que seja solicitado."
            elif self.coins < 4:
                return "Faça de bom grado, sem reclamar"
            elif self.coins < 8:
                return "Diga não, mas reconsidere se necessário."
            else:
                return "Diga não com muita firmeza."
        return ""

    def wrap_text(self, text: str, width: int = 45) -> str:
        return textwrap.fill(text, width=width)