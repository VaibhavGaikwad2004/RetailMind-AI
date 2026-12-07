
import { useState } from "react";
import {
  Bot,
  Send,
  User,
  Sparkles,
  MessageSquare,
} from "lucide-react";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";

import { askRetailMind } from "../services/retailmindService";

const suggestedQuestions = [
  "What is our total business revenue?",
  "Which countries generate the highest sales?",
  "Who are our highest spending customers?",
  "Which products require inventory replenishment?",
  "How does inventory replenishment work?",
  "Which forecasting models does RetailMind use?",
];

export default function Assistant() {
  const [messages, setMessages] = useState([
    {
      role: "assistant",
      content:
        "Hello! I'm RetailMind AI, your retail intelligence assistant. Ask me about sales, customers, forecasting, inventory, or business operations.",
    },
  ]);

  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);

  const sendMessage = async (text = question) => {
    const userQuestion = text.trim();

    if (!userQuestion || loading) return;

    setMessages((previous) => [
      ...previous,
      { role: "user", content: userQuestion },
    ]);

    setQuestion("");
    setLoading(true);

    try {
      const response = await askRetailMind(userQuestion);

      setMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          content: response.answer || "I couldn't generate a response.",
        },
      ]);
    } catch (error) {
      console.error("Assistant API error:", error);

      setMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          content:
            "I'm unable to connect to the RetailMind AI service right now. Please check that the backend is running and try again.",
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  const normalizeMarkdown = (content) =>
    String(content || "").replace(/\\\|/g, "|");

  return (
    <div className="flex h-[calc(100vh-120px)] min-h-[600px] flex-col gap-6">
      {/* Page Heading */}
      <div>
        <p className="text-sm text-blue-400">
          WORKSPACE / AI ASSISTANT
        </p>

        <h1 className="mt-2 text-3xl font-bold text-white">
          RetailMind AI Assistant
        </h1>

        <p className="mt-2 text-sm text-gray-500">
          Ask questions and explore insights from your retail business data.
        </p>
      </div>

      {/* Chat Container */}
      <div className="flex min-h-0 flex-1 flex-col overflow-hidden rounded-xl border border-white/10 bg-[#111318]">
        {/* Chat Header */}
        <div className="flex items-center gap-3 border-b border-white/10 px-5 py-4">
          <div className="rounded-xl bg-blue-500/10 p-2.5">
            <Bot size={22} className="text-blue-400" />
          </div>

          <div>
            <h2 className="text-sm font-semibold text-white">
              RetailMind Intelligence
            </h2>
            <p className="mt-1 text-xs text-emerald-400">
              AI Assistant
            </p>
          </div>

          <div className="ml-auto flex items-center gap-2">
            <span className="h-2 w-2 rounded-full bg-emerald-400" />
            <span className="text-xs text-gray-500">
              Ready
            </span>
          </div>
        </div>

        {/* Messages */}
        <div className="flex-1 space-y-6 overflow-y-auto p-5">
          {messages.map((message, index) => (
            <div
              key={index}
              className={`flex gap-3 ${
                message.role === "user"
                  ? "flex-row-reverse"
                  : "flex-row"
              }`}
            >
              {/* Avatar */}
              <div
                className={`flex h-9 w-9 shrink-0 items-center justify-center rounded-xl ${
                  message.role === "user"
                    ? "bg-purple-500/10"
                    : "bg-blue-500/10"
                }`}
              >
                {message.role === "user" ? (
                  <User size={18} className="text-purple-400" />
                ) : (
                  <Bot size={18} className="text-blue-400" />
                )}
              </div>

              {/* Message Bubble */}
              <div
                className={`min-w-0 max-w-[90%] overflow-hidden rounded-xl px-4 py-3 text-sm leading-7 ${
                  message.role === "user"
                    ? "bg-purple-500/10 text-purple-100"
                    : "bg-white/[0.04] text-gray-300"
                }`}
              >
                {message.role === "assistant" ? (
                  <div className="max-w-none break-words text-sm leading-7 [&_h1]:mb-3 [&_h1]:mt-5 [&_h1]:text-xl [&_h1]:font-bold [&_h1]:text-white [&_h2]:mb-3 [&_h2]:mt-5 [&_h2]:text-lg [&_h2]:font-semibold [&_h2]:text-white [&_h3]:mb-2 [&_h3]:mt-4 [&_h3]:font-semibold [&_h3]:text-white [&_p]:my-3 [&_strong]:font-semibold [&_strong]:text-white [&_ul]:my-3 [&_ul]:list-disc [&_ul]:space-y-1 [&_ul]:pl-6 [&_ol]:my-3 [&_ol]:list-decimal [&_ol]:space-y-1 [&_ol]:pl-6 [&_li]:pl-1 [&_a]:text-blue-400 [&_a]:underline">
                    <ReactMarkdown
                      remarkPlugins={[remarkGfm]}
                      components={{
                        table: ({ children }) => (
                          <div className="my-4 w-full overflow-x-auto rounded-lg border border-white/15">
                            <table className="w-full min-w-max border-collapse text-left text-sm">
                              {children}
                            </table>
                          </div>
                        ),

                        thead: ({ children }) => (
                          <thead className="bg-blue-500/10">
                            {children}
                          </thead>
                        ),

                        tbody: ({ children }) => (
                          <tbody className="divide-y divide-white/10">
                            {children}
                          </tbody>
                        ),

                        tr: ({ children }) => (
                          <tr className="transition-colors hover:bg-white/[0.04]">
                            {children}
                          </tr>
                        ),

                        th: ({ children }) => (
                          <th className="whitespace-nowrap border-b border-white/15 px-4 py-3 text-left text-xs font-bold text-blue-300">
                            {children}
                          </th>
                        ),

                        td: ({ children }) => (
                          <td className="whitespace-nowrap border-b border-white/[0.04] px-4 py-3 text-sm text-gray-300">
                            {children}
                          </td>
                        ),

                        code: ({ children }) => (
                          <code className="rounded bg-white/10 px-1.5 py-1 text-blue-300">
                            {children}
                          </code>
                        ),
                      }}
                    >
                      {normalizeMarkdown(message.content)}
                    </ReactMarkdown>
                  </div>
                ) : (
                  <p className="whitespace-pre-wrap">
                    {message.content}
                  </p>
                )}
              </div>
            </div>
          ))}

          {/* Loading Indicator */}
          {loading && (
            <div className="flex items-center gap-3">
              <div className="flex h-9 w-9 items-center justify-center rounded-xl bg-blue-500/10">
                <Bot size={18} className="text-blue-400" />
              </div>

              <div className="rounded-xl bg-white/[0.04] px-4 py-3 text-sm text-gray-400">
                RetailMind is analyzing your question...
              </div>
            </div>
          )}
        </div>

        {/* Suggested Questions */}
        {messages.length === 1 && (
          <div className="border-t border-white/10 px-5 py-4">
            <div className="mb-3 flex items-center gap-2">
              <Sparkles size={15} className="text-blue-400" />

              <p className="text-xs font-medium text-gray-400">
                Suggested Questions
              </p>
            </div>

            <div className="flex flex-wrap gap-2">
              {suggestedQuestions.map((item) => (
                <button
                  key={item}
                  onClick={() => sendMessage(item)}
                  disabled={loading}
                  className="rounded-lg border border-white/10 bg-white/[0.03] px-3 py-2 text-left text-xs text-gray-400 transition hover:border-blue-500/30 hover:bg-blue-500/10 hover:text-blue-300 disabled:opacity-50"
                >
                  {item}
                </button>
              ))}
            </div>
          </div>
        )}

        {/* Input */}
        <form
          onSubmit={(event) => {
            event.preventDefault();
            sendMessage();
          }}
          className="border-t border-white/10 p-4"
        >
          <div className="flex items-center gap-3 rounded-xl border border-white/10 bg-[#171a21] px-4 py-2">
            <MessageSquare
              size={18}
              className="shrink-0 text-gray-500"
            />

            <input
              type="text"
              value={question}
              onChange={(event) => setQuestion(event.target.value)}
              placeholder="Ask RetailMind anything about your business..."
              disabled={loading}
              className="min-w-0 flex-1 bg-transparent py-2 text-sm text-white outline-none placeholder:text-gray-600"
            />

            <button
              type="submit"
              disabled={!question.trim() || loading}
              className="rounded-lg bg-blue-600 p-2.5 text-white transition hover:bg-blue-500 disabled:cursor-not-allowed disabled:opacity-40"
            >
              <Send size={17} />
            </button>
          </div>

          <p className="mt-2 text-center text-xs text-gray-600">
            RetailMind AI can make mistakes. Verify important business decisions.
          </p>
        </form>
      </div>
    </div>
  );
}
