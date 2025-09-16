from dotenv import load_dotenv
import os
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI



load_dotenv()
def main():
    print("Hello from langchain-course!")
    information = '''
                Thomas Cruise Mapother IV (born July 3, 1962) is an American actor and film producer. Regarded as a Hollywood icon,[1][2][3] he has received various accolades, including an Honorary Palme d'Or and three Golden Globe Awards, in addition to nominations for four Academy Awards. As of 2025, his films have grossed over $13.3 billion worldwide,[4] placing him among the highest-grossing actors of all time.[5] One of Hollywood's most bankable stars, he is consistently one of the world's highest-paid actors.[6]

                Cruise began acting in the early 1980s and made his breakthrough with leading roles in Risky Business (1983) and Top Gun (1986), the latter earning him a reputation as a sex symbol.[7] Critical acclaim came with his roles in the dramas The Color of Money (1986), Rain Man (1988), and Born on the Fourth of July (1989). For his portrayal of Ron Kovic in the latter, he won a Golden Globe Award and received a nomination for the Academy Award for Best Actor. As a leading Hollywood star in the 1990s, he starred in commercially successful films, including the drama A Few Good Men (1992), the thriller The Firm (1993), the horror film Interview with the Vampire (1994), and the sports comedy-drama Jerry Maguire (1996); for the latter, he won a Golden Globe Award for Best Actor and his second nomination for the Academy Award for Best Actor. Cruise's performance in the drama Magnolia (1999) earned him another Golden Globe Award and a nomination for the Academy Award for Best Supporting Actor.

                Cruise subsequently established himself as a star of science fiction and action films, often performing his own risky stunts. He played fictional agent Ethan Hunt in eight Mission: Impossible films, beginning with Mission: Impossible (1996) and ending with Mission: Impossible – The Final Reckoning (2025).[8] His other films in the genre include Vanilla Sky (2001), Minority Report (2002), The Last Samurai (2003), Collateral (2004), War of the Worlds (2005), Knight and Day (2010), Jack Reacher (2012), Oblivion (2013), Edge of Tomorrow (2014), and Top Gun: Maverick (2022).

                Cruise holds the Guinness World Record for the most consecutive $100-million-grossing movies, a feat that was achieved during the period of 2012 to 2018.[9] In December 2024, he was awarded the US Navy's highest civilian honor, the Distinguished Public Service Award, in recognition of his "outstanding contributions" to the military, with his screen roles.[10] Forbes ranked him as the world's most powerful celebrity in 2006.[11] He was named People's Sexiest Man Alive in 1990,[12] and received the top honor of "Most Beautiful People" in 1997.[13] Outside his film career, Cruise has been an outspoken advocate for the Church of Scientology, which has resulted in controversy and scrutiny of his involvement in the organization. An aviation enthusiast, he has held a pilot certificate since 1994.[14]
                  '''
    summary_template = '''
                    Given the infomeation {information} about a person i love, I want ypu to create :
                    1. A short summary
                    2. Interesting facts about them
                       '''
    summary_promt_template = PromptTemplate(
        input_variables=["information"],
        template=summary_template
    )
    llm = ChatOpenAI(temperature=0,model='gpt-5-nano')
    chain = summary_promt_template | llm
    response = chain.invoke(input={"information":information})
    print(response.content)

if __name__ == "__main__":
    main()
