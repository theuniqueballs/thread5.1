/** QUIZ·100 — типы, общие для клиента и API (без node-импортов). */

export interface QuizQuestion {
  /** порядковый номер 1..100 */
  n: number;
  /** текст вопроса */
  q: string;
  /** зачем писцу этот ответ (показывается под вопросом) */
  why: string;
}

export interface QuizSection {
  id: string;
  title: string;
  note?: string;
  questions: QuizQuestion[];
}

export interface QuizFile {
  id: string;
  title: string;
  subtitle?: string;
  createdAt?: string;
  sections: QuizSection[];
}

export interface AnswerEntry {
  text: string;
  at: string;
}

export interface AnswersFile {
  quizId: string;
  answers: Record<string, AnswerEntry>;
  updatedAt: string | null;
}
