from google.genai import types

from functions.get_files_info import schema_get_files_info, get_files_info
#CH3 L3 - import schema_get_file_conent, schema_run_python_file, schema_write_file
#CH3 L4 -import actual functions
from functions.get_file_content import schema_get_file_content, get_file_content
from functions.run_python_file import schema_run_python_file, run_python_file
from functions.write_file import schema_write_file, write_file

#CH3 L4 create map using functions
function_map = {
    "get_files_info": get_files_info,
    "get_file_content": get_file_content, 
    "run_python_file": run_python_file,
    "write_file": write_file
}

available_functions = types.Tool(
   function_declarations=[
    schema_get_files_info, 
    #CH3 L3 - update to include schema_get_file_conent, schema_run_python_file, schema_write_file
    schema_get_file_content,
    schema_run_python_file,
    schema_write_file
]
    
)
#CH3 L4
def call_function(function_call_part, verbose=False):
    # Handle verbose printing first
    if verbose: 
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else: 
        print(f" - Calling function: {function_call_part.name}")
    
    # Use the function_map defined at module level (remove the line that recreates it)
    function_to_call = function_map.get(function_call_part.name)
    
    # Check if function was found
    if function_to_call is None:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_call_part.name,  # Use this instead of function_name
                    response={"error": f"Unknown function: {function_call_part.name}"},
                )
            ],
        )
    
    # Add working directory and call the function
    function_call_part.args["working_directory"] = "./calculator"
    result = function_to_call(**function_call_part.args)
    
    # return for a successful function call
    return types.Content(
    role="tool",
    parts=[
        types.Part.from_function_response(
            name=function_call_part.name,
            response={"result": result},
        )
    ],
)
