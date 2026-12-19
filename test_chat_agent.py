"""Offline tests for request flow and CLI behavior."""
from unittest.mock import Mock, patch, call
from types import SimpleNamespace
from chat_agent import direct_llm_chat, create_chat_agent, chat_with_agent, interactive_chat_loop


@patch("chat_agent.model_config")
@patch("chat_agent.lm.OpenAIGPT")
def test_direct_calls(client, config):
    client.return_value.chat.side_effect = [
        SimpleNamespace(message="Yes"), SimpleNamespace(message="Please clarify")
    ]
    assert direct_llm_chat("First", "Second") == ("Yes", "Please clarify")
    assert client.return_value.chat.call_args_list == [call("First"), call("Second")]


@patch("chat_agent.model_config")
@patch("chat_agent.lr.ChatAgentConfig")
@patch("chat_agent.lr.ChatAgent")
def test_agent_configuration(agent, config, model):
    assert create_chat_agent() is agent.return_value
    assert config.call_args.kwargs["name"] == "Assistant"
    assert config.call_args.kwargs["llm"] is model.return_value
    assert config.call_args.kwargs["system_message"] == "You are a helpful assistant."
    agent.assert_called_once_with(config.return_value)


def test_response_extraction():
    agent = Mock()
    agent.llm_response.return_value.content = "Example"
    assert chat_with_agent(agent, "Hello") == "Example"
    agent.llm_response.assert_called_once_with("Hello")


def test_interactive_loop(capsys):
    agent = Mock()
    agent.llm_response.return_value.content = "Hello"
    with patch("builtins.input", side_effect=["Hi", "QUIT"]):
        interactive_chat_loop(agent)
    agent.llm_response.assert_called_once_with("Hi")
    assert "Assistant: Hello" in capsys.readouterr().out
