import os
import re

source_dir = r"C:\Rajesh\Aprompt Engineering\PromptEngineering\7.Conversational Interfaces with LLMs"

files_mapping = {
    "1.md": "01_introduction_and_limitations.md",
    "2.md": "02_chat_completion_api_fundamentals.md",
    "3.md": "03_understanding_roles_and_system_prompt.md",
    "4.md": "04_overview_under_the_hood_and_context_management.md",
    "5.md": "05_how_llms_generate_text.md",
    "6.md": "06_decoding_strategies.md",
    "7.md": "07_chat_completion_behind_the_scenes.md",
    "8.md": "08_memory_vs_prompt_engineering.md",
    "9.md": "09_hands_on_gemini_chat.md",
    "10.md": "10_context_window_token_limits.md",
    "11.md": "11_context_management_strategies.md",
    "12.md": "12_cost_management_and_openai_compatibility.md",
    "summary.md": "13_master_interview_prep_and_revision_guide.md"
}

def clean_content(content):
    # 1. Remove style tags
    content = re.sub(r'<style>.*?</style>', '', content, flags=re.DOTALL)
    
    # 2. Convert bullet points like • to -
    content = content.replace('•', '-')
    
    # 3. Clean up double spaces
    content = re.sub(r' +', ' ', content)
    
    # 4. Standardize headers: Make sure there's a space after #, ##, ###
    content = re.sub(r'^(#+)([^#\s])', r'\1 \2', content, flags=re.MULTILINE)
    
    # 5. Math equations formatting
    # Replace the Cost equation code block in 12.md with LaTeX
    content = content.replace("```\nCost\n\n=\n\nInput Tokens\n\n+\n\nOutput Tokens\n```", "$$\\text{Cost} = \\text{Input Tokens} + \\text{Output Tokens}$$")
    content = content.replace("```\nCost\n=\nInput Tokens\n+\nOutput Tokens\n```", "$$\\text{Cost} = \\text{Input Tokens} + \\text{Output Tokens}$$")
    
    # LaTeX formatting for k and p variables as math where appropriate
    content = re.sub(r'\bTop-k\b', 'Top-$k$', content)
    content = re.sub(r'\bTop-p\b', 'Top-$p$', content)
    content = re.sub(r'\b([Kk]) most probable\b', r'$\1$ most probable', content)
    content = re.sub(r'\b([Pp]) (value|threshold|cumulative)\b', r'$\1$ \2', content)
    content = re.sub(r'\b(threshold|value|parameter) ([KkpP])\b', r'\1 $\2$', content)
    content = re.sub(r'\b([KkpP]) = (\d+(\.\d+)?)\b', r'$\1 = \2$', content)
    content = re.sub(r'\bexceeds ([KkpP])\b', r'exceeds $\1$', content)
    content = re.sub(r'\btuning of ([KkpP])\b', r'tuning of $\1$', content)
    
    lines = content.split('\n')
    cleaned_lines = []
    paragraph_buffer = []
    
    in_code_block = False
    in_table = False
    
    for line in lines:
        stripped = line.strip()
        
        # Track code blocks
        if stripped.startswith('```'):
            in_code_block = not in_code_block
            if paragraph_buffer:
                cleaned_lines.append(" ".join(paragraph_buffer))
                paragraph_buffer = []
            cleaned_lines.append(line)
            continue
            
        if in_code_block:
            cleaned_lines.append(line)
            continue
            
        # Track tables
        if stripped.startswith('|'):
            in_table = True
            if paragraph_buffer:
                cleaned_lines.append(" ".join(paragraph_buffer))
                paragraph_buffer = []
            cleaned_lines.append(line)
            continue
        elif in_table and not stripped.startswith('|') and stripped != '':
            in_table = False
            
        # Check if line is empty
        if not stripped:
            if paragraph_buffer:
                # Flush if the paragraph has become long (> 300 chars)
                # or if the last line ends with a colon (suggesting list introduction)
                buffer_text = " ".join(paragraph_buffer)
                if len(buffer_text) > 300 or paragraph_buffer[-1].endswith(':'):
                    cleaned_lines.append(buffer_text)
                    paragraph_buffer = []
                    cleaned_lines.append('')
            else:
                cleaned_lines.append('')
            continue
            
        # Check if line starts a list, header, blockquote, or separator
        is_list = stripped.startswith(('-', '*', '+')) or re.match(r'^\d+\.', stripped)
        is_header = stripped.startswith('#')
        is_blockquote = stripped.startswith('>')
        is_separator = stripped == '---' or stripped == '___'
        
        if is_list or is_header or is_blockquote or is_separator:
            if paragraph_buffer:
                cleaned_lines.append(" ".join(paragraph_buffer))
                paragraph_buffer = []
            cleaned_lines.append(line)
        else:
            # Regular text, append to paragraph buffer
            paragraph_buffer.append(stripped)
            
    if paragraph_buffer:
        cleaned_lines.append(" ".join(paragraph_buffer))
        
    cleaned_content = "\n".join(cleaned_lines)
    cleaned_content = re.sub(r'\n{3,}', '\n\n', cleaned_content)
    
    return cleaned_content.strip()

# Run restructuring
created_files = []
failed_files = []

for filename, new_filename in files_mapping.items():
    filepath = os.path.join(source_dir, filename)
    new_filepath = os.path.join(source_dir, new_filename)
    
    if os.path.exists(filepath):
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
                
            cleaned = clean_content(content)
            
            with open(new_filepath, 'w', encoding='utf-8') as f:
                f.write(cleaned)
                
            created_files.append((filename, new_filename))
        except Exception as e:
            failed_files.append((filename, str(e)))
    else:
        failed_files.append((filename, "Source file not found"))

print(f"Created files: {created_files}")
print(f"Failed files: {failed_files}")

# Verify and delete original files
deleted_files = []
for filename, new_filename in created_files:
    new_filepath = os.path.join(source_dir, new_filename)
    filepath = os.path.join(source_dir, filename)
    if os.path.exists(new_filepath) and os.path.getsize(new_filepath) > 0:
        try:
            os.remove(filepath)
            deleted_files.append(filename)
        except Exception as e:
            print(f"Error deleting {filename}: {e}")
            
print(f"Deleted original files: {deleted_files}")
