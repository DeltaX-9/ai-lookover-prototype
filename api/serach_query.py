import json
def search_query(event):
    """
    Generate Elasticsearch query based on input parameters.
    
    Args:
        event (dict): Dictionary containing:
            - query (str, optional): Search term
            - size (int): Number of results per page
            - skip (int): Number of results to skip for pagination
            
    Returns:
        dict: Elasticsearch query
    """
    # Base query that always checks for threat_info existence
    base_query = {
        "query": {
            "bool": {
                "must": [
                    {
                        "nested": {
                            "path": "threat_info",
                            "query": {
                                "match_all": {}
                            }
                        }
                    }
                ]
            }
        },
        "sort": [
            {
                "created_at": {
                    "order": "desc"
                }
            }
        ],
        "size": event.get("size", 10),
        "from": event.get("skip", 0)
    }
    
    # If search term is provided, add full-text search capabilities
    if event.get("query") and len(event["query"]) > 0:
        # Add text search to must clause
        base_query["query"]["bool"]["must"].append({
            "bool": {
                "should": [
                    {
                        "multi_match": {
                            "query": event["query"],
                            "fields": [
                                "content.keywords^3",
                                "content.summary^2",
                                "content.title^3",
                                "source.name^2",
                                "metadata.author.text",
                                "metadata.tags.text"
                            ],
                            "type": "best_fields",
                            "operator": "or",
                            "fuzziness": "AUTO"
                        }
                    },
                    {
                        "nested": {
                            "path": "threat_info",
                            "query": {
                                "bool": {
                                    "should": [
                                        {
                                            "match": {
                                                "threat_info.category.text": {
                                                    "query": event["query"],
                                                    "boost": 2
                                                }
                                            }
                                        },
                                        {
                                            "match": {
                                                "threat_info.threat_type.text": {
                                                    "query": event["query"],
                                                    "boost": 2
                                                }
                                            }
                                        },
                                        {
                                            "match": {
                                                "threat_info.attack_vector.text": {
                                                    "query": event["query"],
                                                    "boost": 2
                                                }
                                            }
                                        }
                                    ]
                                }
                            }
                        }
                    },
                    {
                        "nested": {
                            "path": "threat_info.indicators",
                            "query": {
                                "match": {
                                    "threat_info.indicators.value.text": {
                                        "query": event["query"]
                                    }
                                }
                            }
                        }
                    }
                ]
            }
        })
        
        # Add score-based sorting as primary sort
        base_query["sort"].insert(0, {
            "_score": {
                "order": "desc"
            }
        })
        
        # Add highlighting for search results
        base_query["highlight"] = {
            "pre_tags": ["<em>"],
            "post_tags": ["</em>"],
            "fields": {
                "content.keywords": {},
                "content.summary": {},
                "content.title": {},
                "source.name": {},
                "metadata.author.text": {},
                "metadata.tags.text": {},
                "threat_info.category.text": {},
                "threat_info.threat_type.text": {},
                "threat_info.attack_vector.text": {},
                "threat_info.indicators.value.text": {}
            }
        }
    
    return base_query