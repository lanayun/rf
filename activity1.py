import colorama
from colorama import Fore,Style
from textblob import TextBlob

colorama.init()

print(f"{Fore.CYAN} Welcome to sentiment Spy!{Style.RESET_ALL}")

user_name = input(F"{Fore.MAGENTA}Please enter your name: {Style.RESET_ALL}").strip()
if not user_name:
    user_name = "mystery Agent"

conversation_history = []

print(f"\n{Fore.CYAN}Hello, agent {user_name}")
print(f"Type a sentence and i will analyze your sentances with TextBlob and show you the sentiment.")
print(f"Type {Fore.YELLOW}reset{Fore.CYAN}, {Fore.YELLOW}history{Fore.CYAN},"
      f"or {Fore.YELLOW}exit{Fore.CYAN} to quit.{Style.RESET_ALL}\n")

while True:
    user_input = input(f"{Fore.GREEN}>>> {Style.RESET_ALL}").strip()

    if not user_input:
        print(f"{Fore.RED}please enter some text or valid command.{Style.RESET_ALL}")
        continue
    if user_input.lower() == "exit":
        print(f"{Fore.BLUE} exiting Sentiment Spy. Farewell,agent {user_name}!{Style.RESET_ALL}")
        break
    elif user_input.lower() == "reset":
        print(f"{Fore.CYAN} All convensation history cleared!{Style.RESET_ALL}")
        conversation_history.clear()
        continue
    
    elif user_input.lower() == "history":
        if not conversation_history:
            print(f"{Fore.YELLOW}No conversation history.{Style.RESET_ALL}")
        else:
            print(f"{Fore.CYAN}conversation history {Style.RESET_ALL}")
            for idx,(text,polarity,sentiment_tipe) in enumerate(conversation_history,start=1):
                if sentiment_tipe == "Positive":
                    color = Fore.GREEN
                    emoji = "(:"
                elif sentiment_tipe == "Negative":
                    color = Fore.RED
                    emoji = "):"
                else:
                    color = Fore.YELLOW
                    emoji = "/:"

                
                print(f"{idx}. {color}{emoji} {text}"
                      f"Polarity: {polarity:.2f}, {sentiment_tipe}{Style.RESET_ALL}")
        continue
    
    polarity = TextBlob(user_input).sentiment.polarity
    if polarity >0.25:
        emoji = "(:"
        sentiment_tipe = "Positive"
        color = Fore.GREEN
    elif polarity < -0.25:
        emoji = "):"
        sentiment_tipe = "Negative"
    else:
        sentiment_tipe = "Neutral"
        color = Fore.YELLOW
        emoji = "/:"
    

    conversation_history.append((user_input,polarity,sentiment_tipe))

    print(f"{color}{emoji} {sentiment_tipe} sentiment detected"
        f"Polarity: {polarity:.2f}")

