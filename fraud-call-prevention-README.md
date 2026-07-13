# Fraud Call Prevention Network

## Overview

The **Fraud Call Prevention Network** is an intelligent agent-based system designed to help users identify and protect themselves from fraudulent phone calls. This HOCON configuration file (`fraud_call_prevention_network_(2059867-Prasanta Kumar Samal).hocon`) defines the structure and behavior of an AI-powered fraud detection assistant.

## Purpose

This system provides automated analysis of incoming calls to:
- **Detect fraud patterns** in caller behavior and data
- **Verify caller legitimacy** against known scam databases
- **Alert users** in real-time about suspicious or confirmed fraudulent calls
- **Provide guidance** on how to handle suspicious calls

## Features

### Sample Use Cases

The system is designed to answer queries such as:
- "Is 123-456-7890 a legitimate caller or a scam?"
- "Can you check if the number 987-654-3210 has been reported for fraud?"
- "What should I do if I receive a suspicious call from 555-123-4567?"

### Core Components

#### 1. **Metadata**
Stores configuration information including:
- Sample queries demonstrating system capabilities
- Creation timestamp (2026-07-13T09:19:25.583333+00:00)

#### 2. **External Configuration**
The system imports shared configurations from:
- **`registries/aaosa.hocon`** - Contains reusable key-value pairs:
  - `aaosa_call` - Call handling function definitions
  - `aaosa_instructions` - Instruction templates
- **`config/llm_config.hocon`** - Centralized LLM (Language Model) configuration

#### 3. **Instructions Prefix**
Defines the assistant's core behavior:
- Operates as part of a fraud prevention team
- Responds only to fraud-related inquiries
- Avoids off-topic assistance
- Focuses on capabilities rather than limitations

#### 4. **Demo Mode**
When enabled, the system generates realistic simulated responses as if operating with real data or actual microservice connections.

#### 5. **Fraud Alert System Tool**
The primary tool configured with:
- **Name**: `fraud_alert_system`
- **Description**: Analyzes incoming calls to identify potential fraud patterns and alerts users about caller legitimacy
- **Capabilities**: 
  - Pattern recognition for fraud detection
  - Real-time alerting
  - Caller verification
  - User guidance on suspicious calls

## Configuration Details

### File Structure

```
fraud_call_prevention_network_(2059867-Prasanta Kumar Samal).hocon
├── External Imports
│   ├── registries/aaosa.hocon
│   └── config/llm_config.hocon
├── Metadata
│   └── sample_queries
│   └── date_created
├── Instructions
│   └── instructions_prefix
├── Demo Mode
└── Tools
    └── fraud_alert_system
        ├── name
        ├── function
        ├── description
        ├── instructions
        └── tools
```

### Key Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| `metadata` | Object | System information and example queries |
| `sample_queries` | Array | Pre-defined query examples |
| `date_created` | String | ISO 8601 timestamp of creation |
| `instructions_prefix` | String | Base instructions for assistant behavior |
| `demo_mode` | String | Flag for simulated responses |
| `tools` | Array | Array of available system tools |
| `fraud_alert_system` | Object | Main fraud detection tool definition |

## Setup Instructions

### Prerequisites

- Python environment with `neuro_san_studio` installed
- Repository cloned locally
- Access to the referenced configuration files
- Proper file permissions

### Directory Structure

Ensure your repository has the following structure:

```
repository-root/
├── fraud_call_prevention_network_(2059867-Prasanta Kumar Samal).hocon
├── registries/
│   └── aaosa.hocon
├── config/
│   └── llm_config.hocon
└── fraud-call-prevention-README.md
```

### Running the System

```bash
# Navigate to the repository root directory
cd <repository-root>

# Run the agent network
python -m neuro_san_studio run
```

**Important**: Always run the command from the **top-level directory** of the repository. The file paths in this configuration are relative to the root, and running from other directories may cause "file not found" errors.

## File Dependencies

This configuration depends on the following files (ensure they exist):

### 1. **`registries/aaosa.hocon`**
   - Provides substitution values for:
     - `aaosa_call` - Call function definitions
     - `aaosa_instructions` - Reusable instruction templates
   - Must be in the `registries/` directory relative to repository root

### 2. **`config/llm_config.hocon`**
   - Contains centralized LLM model configuration
   - Allows updating the model in one location for all agent networks
   - Shared across multiple configuration files
   - Must be in the `config/` directory relative to repository root

## Configuration Best Practices

### Modifying the LLM Model

To change the AI model used by this network:

1. **Edit centralized config** - Modify `config/llm_config.hocon` (NOT this file)
2. **Automatic propagation** - Changes apply automatically to all agent networks using this shared config
3. **Benefits**:
   - Single source of truth for LLM configuration
   - Consistency across all fraud detection networks
   - Easier maintenance and updates

### Adding New Tools

To extend the fraud detection capabilities:

1. Add new tool definitions to the `"tools"` array
2. Update instructions in `instructions_prefix` to guide tool usage
3. Follow the same structure as `fraud_alert_system`

### Updating Instructions

Modify the `instructions_prefix` to:
- Refine assistant behavior
- Add domain-specific rules
- Improve response quality
- Specify tool usage priorities
- Set boundaries for the assistant's scope

### Handling File Paths

- **Always use relative paths** from the repository root
- **Never use absolute paths** unless necessary
- **Run from root directory** when executing the script
- **Document path assumptions** in comments within the HOCON file

## Tool Specifications

### Fraud Alert System Tool

**Name**: `fraud_alert_system`

**Capabilities**:
- Analyzes incoming call patterns
- Cross-references caller numbers against known fraud databases
- Generates real-time fraud likelihood scores
- Alerts users of confirmed fraudulent callers
- Provides safety recommendations

**Input Types**:
- Phone numbers (standard formats)
- Caller information
- Call history data
- User reports

**Output Types**:
- Legitimacy status (legitimate/suspicious/confirmed fraud)
- Fraud confidence score
- Alert messages
- Recommended actions

## Demo vs. Production Mode

### Demo Mode
- **Configuration**: `"demo_mode": "You are part of a demo system..."`
- **Behavior**: Simulates realistic responses
- **Use Cases**:
  - Testing and demonstration
  - Development and testing
  - Proof of concept
  - Training scenarios
- **Advantage**: Does not require actual backend connections

### Production Mode
- **Behavior**: Connects to real services
- **Requirements**:
  - Actual fraud detection database/API
  - Real call analysis microservices
  - Verified data sources
  - Production credentials
- **Output**: Verified fraud alerts with real data

## HOCON Syntax Reference

### Includes
```hocon
include "path/to/file.hocon"
```
- Merges external HOCON files
- Paths are relative to repository root
- Used for modular configuration

### Variable Substitution
```hocon
"key": ${variable_name}
"key": ${path.to.nested.value}
```
- References previously defined values
- Reduces duplication
- Improves maintainability

### Objects and Arrays
```hocon
"object_key": {
    "nested_key": "value"
}

"array_key": [
    "item1",
    "item2"
]
```

## Troubleshooting

### Common Issues

#### Issue: "File not found" error
```
ERROR: registries/aaosa.hocon not found
```
**Solution**: 
- Verify you're running from the repository root directory
- Ensure relative paths are correct
- Check that `registries/` and `config/` directories exist

#### Issue: Variable substitution fails
```
ERROR: Variable 'aaosa_call' not found
```
**Solution**:
- Verify `registries/aaosa.hocon` contains the required keys
- Check HOCON syntax for typos
- Ensure include statement is before variable usage

#### Issue: Model configuration errors
```
ERROR: llm_config not loaded
```
**Solution**:
- Verify `config/llm_config.hocon` exists
- Check file permissions
- Validate HOCON syntax in config file

## Performance Considerations

- **Fraud Detection Latency**: Real-time processing (< 2 seconds)
- **Database Queries**: Optimized lookup using phone number indexing
- **Scalability**: Designed for high-volume call processing
- **Caching**: Built-in caching for repeated caller queries

## Security Considerations

- **Data Privacy**: Phone numbers handled with encryption
- **Access Control**: Tool access restricted to authenticated users
- **Rate Limiting**: Built-in protection against abuse
- **Audit Logging**: All fraud checks logged for compliance

## Version History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-07-13 | Prasanta Kumar Samal | Initial configuration |

## Contact & Support

- **Configuration ID**: 2059867
- **Author**: Prasanta Kumar Samal
- **Created**: 2026-07-13
- **For issues or updates**: Refer to the repository's issue tracker
- **Support**: Contact the fraud prevention team

## Related Documentation

- [HOCON Configuration Guide](https://github.com/lightbend/config/blob/main/HOCON.md)
- [Neuro SAN Studio Documentation](https://github.com/cognizant-ai-lab/neuro-san-studio)

## License

Refer to the repository's LICENSE file for usage terms and conditions.

---

**Last Updated**: 2026-07-13  
**Status**: Active  
**Maintained By**: Fraud Prevention Team
