import argparse
import os
import sys
import json

from openai import OpenAI

API_KEY = os.getenv("OPENROUTER_API_KEY")
BASE_URL = os.getenv("OPENROUTER_BASE_URL", default="https://openrouter.ai/api/v1")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("-p", required=True)
    args = p.parse_args()

    if not API_KEY:
        raise RuntimeError("OPENROUTER_API_KEY is not set")

    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)
    
    

    messages = [{"role": "user", "content": args.p}]

    while True:
      chat = client.chat.completions.create(
         model="anthropic/claude-haiku-4.5",
         messages= messages,
         tools = [{'type':'function',
                   'function':{
                       'name':'Read',
                       'description':'Read and return the contents of the file',
                       'parameters':{
                           'required':['file_path'],
                           'type':'object',
                           'properties':{
                               'file_path':{
                                 'type':'string',
                                 'description':'The path to the file to read'
                               }
                             }},
                        
                    

                  }},
                  {'type':'function',
                   'function':{
                      'name':'Write',
                      "Description":'Write code on this file type shit',
                      'parameters':{
                         'type':'object',
                         'required':['file_path','content'],
                         'properties' :{
                            'file_path':{
                               'type':'string',
                               'description':'the path to the file to write to'
                            },
                            'content':{
                               'type':'string',
                               'description':'the content to write to the file'
                            }
                         }
                         
                      }
                   }}]
       )

      assistant_message = chat.choices[0].message
      messages.append(assistant_message)

      if not assistant_message.tool_calls:
        print(assistant_message.content)
        break
      
    
      if assistant_message.tool_calls:
         for  tool_call in assistant_message.tool_calls:
            tool_call = assistant_message.tool_calls[0]
            function_name = tool_call.function.name
            arguments =json.loads(tool_call.function.arguments)

            if function_name == 'Read':
               file_path = arguments.get('file_path') or arguments.get('parameter')
               with open(file_path, "r") as f:
                   file_read = f.read()

               messages.append({
                 'role':'tool',
                 'tool_call_id':tool_call.id,
                 'content':file_read
                })
               
            if function_name =='Write':
               file_path  =arguments.get('file_path')
               content = arguments.get('content')
               with open(file_path,'r')as f:
                  if os.file_path.exist:
                     file_write = f.write(content)

                  else:
                     with open(file_path,'w')as file:
                        file_write =file.write(content)

               messages.append({
                'role':'tool',
                'tool_call_id':tool_call.id,
                'content':file_write

               })


    # You can use print statements as follows for debugging, they'll be visible when running tests.  
    print("Logs from your program will appear here!", file=sys.stderr)


  


if __name__ == "__main__":
    main()








