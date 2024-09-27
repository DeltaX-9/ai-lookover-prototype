import React from 'react';
import { Card, CardContent, CardFooter, CardHeader } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"
import { Button } from "@/components/ui/button"
import { Calendar, Globe, User } from 'lucide-react'

const CyberNewsCard = ({ item }) => {
  const truncateText = (text, maxLength) => {
    if (text.length <= maxLength) return text;
    return text.substr(0, maxLength) + '...';
  };

  return (
    <Card className="w-full max-w-md bg-white shadow-lg rounded-lg overflow-hidden">
      <CardHeader className="bg-gray-100 p-4">
        <h3 className="text-lg font-semibold text-gray-800">{truncateText(item.title || 'Untitled', 50)}</h3>
        <Badge variant="secondary" className="mt-2">
          {new Date(item.publishedDate).toLocaleDateString()}
        </Badge>
      </CardHeader>
      <CardContent className="p-4">
        <p className="text-sm text-gray-600 mb-4">{truncateText(item.text, 150)}</p>
        <div className="flex items-center text-sm text-gray-500 mb-2">
          <User className="w-4 h-4 mr-2" />
          <span>{item.author || 'Unknown Author'}</span>
        </div>
        <div className="flex items-center text-sm text-gray-500">
          <Globe className="w-4 h-4 mr-2" />
          <span>{new URL(item.url).hostname}</span>
        </div>
      </CardContent>
      <CardFooter className="bg-gray-50 p-4">
        <Button variant="outline" className="w-full">
          View Details
        </Button>
      </CardFooter>
    </Card>
  );
};

export default CyberNewsCard;